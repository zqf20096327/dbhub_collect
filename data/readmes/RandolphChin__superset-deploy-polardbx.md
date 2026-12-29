# Superset 6.1.0 + PolarDB-X 部署手册
本手册分两步，互不混合：

| 步骤 | 目录 | 产出 | 何时执行 |
|---|---|---|---|
| 第 1 部分：构建镜像 | `build/` | 一个完整镜像 `superset:6.1.0` | 首次，以及补丁或依赖变化时 |
| 第 2 部分：配置与运行 | `run/` | 运行中的服务 | 每台服务器 |

服务器目录：

```text
/data/dockerData/superset/
├── build/                      # 构建镜像用，可放在单独的构建机上
│   ├── Dockerfile
│   ├── superset_config.py          # 官方 6.1.0 Docker 基础配置
│   ├── superset_config_docker.py   # 补丁与自定义配置
│   ├── compile_translations.py
│   └── translations/zh/LC_MESSAGES/messages.po   # 按 1.2 下载
├── run/                        # 运行用
│   ├── docker-compose.yml
│   ├── .env.example
│   └── .env
├── data/                       # 持久化数据
└── backup/
```

## 1. 构建镜像

### 1.1 镜像包含什么

| 打入镜像 | 说明 |
|---|---|
| `PyMySQL`、`mysqlclient==2.3.2`、`psycopg2-binary` | 直接写在 Dockerfile 中，启动时不再安装 |
| PolarDB-X 补丁 | `get_schema_names` 与 `_show_create_table` 兼容处理 |
| 中文语言包与默认中文配置 | 官方 6.1.0 镜像不带中文翻译 |
| Redis 认证、嵌入看板的配置代码 | 具体密码、密钥在运行时提供 |

补丁必须打入镜像：它调用 SQLAlchemy MySQL dialect 的内部方法，与镜像内版本耦合，应随镜像一起测试和发布。补丁只对 `POLARDBX_HOST`/`POLARDBX_PORT` 匹配的连接生效，不影响其他数据源。

密码、密钥、地址、端口和数据不进镜像。

### 1.2 下载中文词条文件（只需一次）

```bash
cd /data/dockerData/superset/build
mkdir -p translations/zh/LC_MESSAGES
curl -fL -o translations/zh/LC_MESSAGES/messages.po \
  https://raw.githubusercontent.com/apache/superset/6.1.0/superset/translations/zh/LC_MESSAGES/messages.po
```

访问不了 GitHub 时，从 6.1.0 源码包取出同一路径的文件上传。版本必须与镜像一致。上游中文词条不完整，少量界面仍会显示英文。

### 1.3 构建

按本地是否已有基础镜像，选择其一。两种情况构建时都需要访问 Debian 软件源和 Python 包索引来安装依赖（本地有镜像不代表可以离线构建）。

`superset/redis`、`superset/postgres` 只是本地标签，必须先拉取官方镜像再用 `docker tag` 改名，**不要直接 `docker pull superset/...`**，那不是官方镜像。Compose 已设置 `pull_policy: never`，缺少镜像时会直接报错，不会联网拉取。

#### 情况 A：本地已有镜像（或 tar 包）

```bash
# 1. 从 tar 包导入（镜像已在本地则跳过）
docker load -i <镜像包>.tar

# 2. 确认 apache/superset:6.1.0、postgres:17、redis:7 的实际名称
docker images

# 3. 给 Redis、PostgreSQL 改名（已改过则跳过）
docker tag redis:7 superset/redis:7
docker tag postgres:17 superset/postgres:17

# 4. 构建，不要加 --pull
cd /data/dockerData/superset/build
docker build -t superset:6.1.0 .
```

名称与默认值不同时：

```bash
# Superset 基础镜像名称不同
docker build --build-arg BASE_IMAGE=<实际名称:标签> -t superset:6.1.0 .
```

`docker tag` 左侧填本地实际名称。改名后的名称与 `run/.env` 的 `POSTGRES_IMAGE`、`REDIS_IMAGE` 保持一致。

#### 情况 B：本地没有镜像

```bash
# 1. 拉取三个官方镜像
docker pull apache/superset:6.1.0
docker pull postgres:17
docker pull redis:7

# 2. 改名
docker tag redis:7 superset/redis:7
docker tag postgres:17 superset/postgres:17

# 3. 构建
cd /data/dockerData/superset/build
docker build -t superset:6.1.0 .
```

内网使用 Python 镜像源时，两种情况都可追加 `--build-arg PIP_INDEX_URL=<镜像源>`。

### 1.4 检查镜像

```bash
docker run --rm --entrypoint sh superset:6.1.0 -c \
  'python -c "import pymysql, MySQLdb, psycopg2; print(\"drivers OK\")" \
   && ls /app/pythonpath /app/superset/translations/zh/LC_MESSAGES'
```

应看到 `drivers OK`、两个配置文件，以及 `messages.mo`、`messages.json`。

### 1.5 离线服务器

目标服务器无法联网时，在相同 CPU 架构的联网机器上完成构建，再导出：

```bash
docker save superset:6.1.0 superset/postgres:17 superset/redis:7 | gzip > superset-offline.tar.gz
# 目标服务器
gunzip -c superset-offline.tar.gz | docker load
```

目标服务器只需要 `run/` 目录。

## 2. 配置与运行

### 2.1 创建配置文件和数据目录

```bash
cd /data/dockerData/superset/run
cp .env.example .env
chmod 600 .env
# 目录名按 .env 中的 SUPERSET_DATA_ROOT 与各 *_SUBDIR 创建，默认值如下
mkdir -p /data/dockerData/superset/data/{superset_home,postgres,redis}
```

Superset 以非 root 用户运行，数据目录需可写：

```bash
docker run --rm --entrypoint id superset:6.1.0      # 查看 UID/GID
chown -R <UID>:<GID> /data/dockerData/superset/data/superset_home
```

### 2.2 镜像

| 变量 | 默认值 |
|---|---|
| `SUPERSET_IMAGE` | `superset:6.1.0` |
| `POSTGRES_IMAGE` | `superset/postgres:17` |
| `REDIS_IMAGE` | `superset/redis:7` |

服务器本地已有其他标签时可修改。已有数据目录不能跨 PostgreSQL 大版本直接换镜像。

### 2.3 端口

三个宿主机端口默认使用官方端口。需要更改时，只改 `run/.env` 中对应变量，无需修改 `docker-compose.yml`；`.env` 中不设置（删除该行）则自动使用下表默认值。

| 服务 | 变量 | 默认值 | 容器内端口（不要改） |
|---|---|---|---|
| Superset | `SUPERSET_HOST_PORT` | `8088` | `8088` |
| PostgreSQL | `POSTGRES_HOST_PORT` | `5432` | `5432` |
| Redis | `REDIS_HOST_PORT` | `6379` | `6379` |

改完 `.env` 后执行 `docker compose up -d`，Compose 会读取新值并重建受影响的容器。服务器上已有 PostgreSQL 或 Redis 占用了 5432、6379 时，启动会报端口已被占用，此时在 `.env` 中改 `POSTGRES_HOST_PORT`、`REDIS_HOST_PORT` 即可，不影响 Superset 的连接。`DATABASE_PORT`、`REDIS_PORT` 是 Superset 在容器网络内连接用的端口，保持 `5432`、`6379`，不要改成宿主机端口。

修改 Superset 端口后，后端和前端中配置的 Superset 访问地址需要同步更新。

#### 哪些端口可以对外

嵌入看板时，用户浏览器直接访问 Superset，所以只有 Superset 需要对外。Superset、Worker 连接 PostgreSQL 和 Redis 走容器内部网络，不使用宿主机端口。

| 服务 | 监听地址变量 | 默认值 | 含义 |
|---|---|---|---|
| Superset | `SUPERSET_BIND_IP` | `0.0.0.0` | 所有网卡，外部可访问 |
| PostgreSQL | `POSTGRES_BIND_IP` | `127.0.0.1` | 仅本机 |
| Redis | `REDIS_BIND_IP` | `127.0.0.1` | 仅本机 |

需要更改时只改 `run/.env`，再执行 `docker compose up -d`。PostgreSQL、Redis 一般不要改为 `0.0.0.0`。Docker 发布的端口通常绕过 ufw、firewalld，直接暴露会有被扫描和爆破的风险。公网部署建议前面加 Nginx 等反向代理并启用 HTTPS，此时可将 `SUPERSET_BIND_IP` 改为 `127.0.0.1`，只让代理访问。

### 2.4 数据卷挂载

宿主机路径由公共前缀加各服务子目录拼接而成，均在 `run/.env` 中配置：`SUPERSET_DATA_ROOT/<子目录>`。

| 变量 | 默认值 | 实际宿主机路径（默认） | 容器内路径（不要改） | 用途 |
|---|---|---|---|---|
| `SUPERSET_DATA_ROOT` | `/data/dockerData/superset/data` | 公共前缀 | | |
| `SUPERSET_HOME_SUBDIR` | `superset_home` | `/data/dockerData/superset/data/superset_home` | `/app/superset_home` | Superset 上传及运行文件 |
| `POSTGRES_DATA_SUBDIR` | `postgres` | `/data/dockerData/superset/data/postgres` | `/var/lib/postgresql/data` | 元数据库 |
| `REDIS_DATA_SUBDIR` | `redis` | `/data/dockerData/superset/data/redis` | `/data` | Redis AOF 数据 |

不设置子目录变量时使用默认值。修改后需先创建目录并设置权限（见 2.1），再执行 `docker compose up -d`。已有数据时，改子目录名等于换了一份空数据，需要先把旧目录迁移过去。

如果 Docker 数据根目录本身是 `/data/dockerData`（`docker info -f '{{.DockerRootDir}}'`），不要对 `/data/dockerData` 整体做 `chown` 或清理。

### 2.5 密码、密钥与连接

| 变量 | 说明 |
|---|---|
| `DATABASE_PASSWORD`、`EXAMPLES_PASSWORD` | 元数据库密码。数据库初始化后，只改 `.env` 不会改库内密码 |
| `REDIS_PASSWORD` | 必填，Redis、缓存和 Celery 共用 |
| `SUPERSET_SECRET_KEY` | 已有实例必须沿用原值，否则保存的数据库密码无法解密 |
| `ADMIN_PASSWORD` | 只在首次创建管理员时生效 |
| `SUPERSET_JWT_SECRET` | 必填，须与后端 `superset.jwt-secret` 一致 |
| `SUPERSET_AUDIENCE`、`GUEST_TOKEN_JWT_EXP_SECONDS`、`GUEST_ROLE_NAME` | 嵌入看板参数 |
| `POLARDBX_HOST`、`POLARDBX_PORT` | 须与数据源 URI 完全一致，否则补丁不生效 |

密钥用 `openssl rand -hex 32` 分别生成。密码使用字母数字，避免解析问题。

本专用容器与服务器已有的 PostgreSQL/Redis 相互独立：服务名 `superset-db`、`superset-redis`，容器名 `superset_postgres`、`superset_redis`、`superset_app`、`superset_init`、`superset_worker`、`superset_worker_beat`，网络 `superset-network`。启动前用 `docker ps -a` 确认没有重名或端口占用。

### 2.6 启动

```bash
cd /data/dockerData/superset/run
docker compose config --quiet
docker compose up -d
docker compose ps
docker compose logs -f superset-init
```

`superset-init` 成功退出后，Web 和 Worker 才会启动。修改 `.env` 后执行 `docker compose up -d --force-recreate`，不需要重新构建镜像。

日志中出现 `Skipping local overrides` 是正常的。Redis 验证：

```bash
docker exec superset_redis redis-cli ping                     # 预期 PONG
docker exec superset_redis sh -c 'unset REDISCLI_AUTH; redis-cli ping'   # 预期 NOAUTH Authentication required
```
浏览器http://127.0.0.1:8088    帐户名admin 密码为环境变量中设置密码，默认CHANGE_ME
### 2.7 追加 Python 依赖

不要在运行时安装依赖，也不要挂载 `requirements-local.txt`。官方启动脚本只要发现容器内存在该文件（哪怕内容为空），就会在每次启动时执行安装，离线服务器会失败。需要新增依赖时，修改 `build/Dockerfile` 并重新构建镜像。

离线环境另请保持容器以非 root 用户运行，不要在 compose 中加 `user: root`，否则官方脚本会在 Init 和 Web 容器中联网安装 PostgreSQL 依赖。

## 3. PolarDB-X 数据源验收

保持现有 URI：

```text
mysql+pymysql://用户名:密码@10.35.18.254:50494/pigment_tianyu?charset=utf8mb4
```

在 Advanced → Other → Engine Parameters 中保留：

```json
{
  "connect_args": {
    "autocommit": true,
    "init_command": "SET SESSION autocommit = 1"
  }
}
```

确认容器网络可访问 PolarDB-X：

```bash
docker exec superset_app python -c "import socket; s=socket.create_connection(('10.35.18.254', 50494), 5); print('PolarDB-X network OK'); s.close()"
```

依次验收：
1. Test Connection；
2. SQL Lab 执行 `SELECT 1;`；
3. Schema 列表；
4. 表列表；
5. 字段反射。

**补丁只在连接的 host/port 与 `POLARDBX_HOST` / `POLARDBX_PORT` 完全一致时生效。** 镜像内不写死业务 IP，代码默认值为本机 `127.0.0.1:8527`；真实地址只在 `run/.env` 中配置（`.env.example` 示例为 `10.35.18.254:50494`，请按实际环境核对）。未设置 `POLARDBX_HOST` 时日志会出现 warning。

若 Schema 为空，检查 `POLARDBX_HOST` / `POLARDBX_PORT` 是否与连接 URI 一致，以及账号是否有 `SHOW DATABASES` 权限。若字段反射失败，检查 `SHOW CREATE TABLE` DDL 和 `_show_create_table` 补丁。

## 4. Embedded Dashboard 验收

Superset：
1. 打开目标 Dashboard；
2. `...` → Embed dashboard；
3. 记录 Embed UUID；
4. Allowed Domains 配置前端 Origin（协议、域名、端口，不含页面路径）；
5. 确认 `EMBEDDED_SUPERSET=True`；
6. Guest Role `Public` 仅授予必要查看权限。

后端与 Superset 必须一致：

| 项目 | 后端 | Superset |
|---|---|---|
| 算法 | HS256 | `GUEST_TOKEN_JWT_ALGO` |
| 密钥 | `superset.jwt-secret` | `SUPERSET_JWT_SECRET` |
| Audience | `superset.audience` | `SUPERSET_AUDIENCE` |
| 有效期 | `superset.exp-seconds` | `GUEST_TOKEN_JWT_EXP_SECONDS` |
| 资源 ID | Embed UUID | Embed UUID |

不要将 JWT 密钥放入前端。

当前配置保留 `TALISMAN_ENABLED=False` 以兼容现有嵌入行为。这不是长期公网生产的理想安全状态。上线前应配置 CSP `frame-ancestors` 白名单、验证 HTTPS/反向代理后再评估启用 Talisman。
