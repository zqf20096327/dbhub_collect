# 学生课程成绩管理系统

GitHub 仓库：https://github.com/Zzzpyenpp/opengauss-course-system

一个面向数据库系统实验的三层架构 Web 应用：**Vue 3 + Spring Boot + openGauss**，并提供完整的 Docker 封装与一键部署方式。

- 学号：**U202442564**
- 数据库：openGauss（已部署在虚拟机中）
- 演示数据库：`course_mgmt`，业务 schema：`course`

---

## 1. 项目功能

| 模块 | 功能 |
| --- | --- |
| 数据概览 | 学生数、课程数、成绩数、平均分、及格率、优秀率；成绩区间分布；课程平均分排行 |
| 学生管理 | 分页查询、关键词搜索、新增、编辑、删除 |
| 课程管理 | 分页查询、容量展示、新增、编辑、删除；容量不能小于已选人数 |
| 成绩管理 | 按学生/课程/学期筛选、录入、修改、删除；同一学生同一课程唯一；课程容量控制 |
| 健康检查 | 页面实时显示 openGauss 连接状态，数据库断开时给出明确提示 |

删除学生或课程时，数据库外键 `ON DELETE CASCADE` 会同步删除关联成绩，前端会进行二次确认。

---

## 2. 三层架构

```mermaid
flowchart LR
    Browser["浏览器<br/>Vue 3 单页应用"] -->|HTTP :8088| Nginx["frontend 容器<br/>Nginx 静态资源 + /api 反向代理"]
    Nginx -->|/api| Spring["backend 容器<br/>Spring Boot Controller / Service / Repository"]
    Spring -->|JDBC :5432| DB[("openGauss 虚拟机<br/>course_mgmt / schema course")]
```

- **表现层**：Vue 3 + Element Plus，构建为静态资源，由 Nginx 托管。
- **业务/应用层**：Spring Boot 3、JdbcTemplate、HikariCP；Controller → Service → Repository 分层。
- **数据层**：虚拟机中的 openGauss；独立 schema `course`、三张核心表、约束、索引和视图。
- **容器边界**：前端、后端各一个 Docker 容器；数据库作为外部基础设施，留在虚拟机中，避免重复部署。

---

## 3. 目录结构

```text
opengauss-course-system/
├── backend/                       # Spring Boot 后端
│   ├── Dockerfile                 # Maven 构建 + JRE 运行（多阶段）
│   ├── pom.xml
│   ├── maven-settings.xml         # 阿里云 Maven 镜像
│   └── src/main/
│       ├── java/com/example/coursemgmt/
│       │   ├── common/            # 统一响应、分页、异常处理
│       │   ├── controller/        # REST API
│       │   ├── dto/               # 请求参数校验
│       │   ├── model/             # 查询结果模型
│       │   ├── repository/        # SQL / 数据访问
│       │   └── service/           # 业务规则与事务
│       └── resources/application.yml
├── frontend/                      # Vue 3 前端
│   ├── Dockerfile                 # Node 构建 + Nginx 运行（多阶段）
│   ├── nginx.conf                 # /api 反向代理、history 回退
│   └── src/
│       ├── api/                   # Axios 封装
│       ├── router/                # 页面路由
│       ├── styles/
│       ├── views/                 # 概览、学生、课程、成绩
│       └── App.vue
├── database/
│   ├── 00_create_user_and_db.sql  # 创建应用账号和数据库
│   ├── 01_schema.sql              # 建表、约束、索引、视图
│   ├── 02_seed_data.sql           # 演示数据
│   ├── 03_verify.sql              # 验证查询
│   └── 99_reset.sql               # 删除业务 schema 及全部对象（慎用）
├── docs/实验报告.md
├── docker-compose.yml
├── .env.example
├── deploy.bat                     # Windows Docker 一键部署
├── start-all.bat                  # 本地一键启动后端 + 前端
├── run-backend.bat                # 只启动后端（读取 .env）
└── stop.bat
```

---

## 4. 数据库设计（重点）

### 4.1 关系模型

```mermaid
erDiagram
    STUDENT ||--o{ SCORE : "拥有成绩"
    COURSE  ||--o{ SCORE : "被选修"

    STUDENT {
        bigint id PK
        varchar student_no UK
        varchar name
        varchar gender
        date birth_date
        varchar major
        varchar class_name
        varchar phone
        varchar email
        timestamp created_at
        timestamp updated_at
    }
    COURSE {
        bigint id PK
        varchar course_code UK
        varchar name
        numeric credit
        integer hours
        varchar teacher
        varchar semester
        integer capacity
        timestamp created_at
    }
    SCORE {
        bigint id PK
        bigint student_id FK
        bigint course_id FK
        numeric score
        date exam_date
        timestamp created_at
    }
```

- `score` 是学生与课程的多对多联系表；
- `(student_id, course_id)` 唯一，保证同一学生同一课程只有一条成绩；
- 成绩范围由 `CHECK (score >= 0 AND score <= 100)` 约束；
- 删除学生或课程时成绩级联删除；
- 三张表满足 3NF，非主属性完全依赖主键，不存在传递依赖。

### 4.2 索引与视图

| 对象 | 用途 |
| --- | --- |
| `uk_student_no` / `uk_course_code` | 业务唯一键 |
| `uk_score_student_course` | 唯一约束，同时服务按学生查询 |
| `idx_student_name`、`idx_student_class` | 学生姓名/班级过滤 |
| `idx_course_semester` | 按学期筛选课程 |
| `idx_score_course`、`idx_score_exam_date` | 课程维度统计、考试日期过滤 |
| `v_score_detail` | 学生 + 课程 + 成绩明细视图 |
| `v_student_summary` | 学生课程数、平均分、已修学分视图 |

更完整的数据字典、3NF 分析和访问路径说明见 [docs/实验报告.md](docs/实验报告.md)。

---

## 5. 快速部署

### 5.1 前置条件

1. Windows 已安装并启动 Docker Desktop（Linux 安装 Docker Engine + Compose 亦可）。
2. openGauss 虚拟机已启动，数据库端口（默认 `5432`）可从 Windows 主机访问。
3. 已获取虚拟机的 IP，例如 `192.168.56.101`。

先验证网络连通性（Windows PowerShell）：

```powershell
Test-NetConnection 192.168.56.101 -Port 5432
# TcpTestSucceeded : True 表示端口可达
```

### 5.2 配置 openGauss 允许远程连接

> 以下命令在 openGauss 虚拟机内执行，使用安装用户 `omm`。路径/服务名按你的实际安装调整。
> 不要直接照抄示例 IP，请换成你自己的虚拟机 IP 和 Windows 主机 IP。

```bash
# 0) 先确认 openGauss 是否已经启动、实际端口是多少
gs_om -t status --detail
gs_guc check -I all -c "port"
gs_guc check -I all -c "listen_addresses"

# 如果未启动：
gs_om -t start

# 1) 允许虚拟机网卡 IP 监听（如果已经是 * 可跳过；生产环境不建议使用 *）
gs_guc set -I all -c "listen_addresses='localhost,192.168.56.101'"

# 2) 允许 Windows 主机访问（示例：VMware 仅主机网段中 Windows 侧地址为 192.168.56.1）
gs_guc reload -N all -I all -h "host all course_app 192.168.56.1/32 sha256"

# 3) listen_addresses 属于重启生效参数
gs_ctl restart -D $GAUSSDATA
```

如果 `gs_guc check -c "port"` 显示的不是 `.env` 里的端口，请以数据库实际端口为准修改 `.env` 的 `DB_PORT`，不要强行改数据库端口。

说明：

- `pg_hba.conf` 也可以直接编辑，然后执行 `gs_ctl reload -D $GAUSSDATA`。
- 如果 Docker Desktop 的出网源地址不是 `192.168.56.1`，可先查看 openGauss 的日志/连接报错，把允许网段改成实际来源；实验环境临时排障也可使用：
  ```bash
  gs_guc reload -N all -I all -h "host all all 0.0.0.0/0 sha256"
  ```
  该规则安全性较低，**联调完成后应删除**。
- 如启用了防火墙，需要放行 5432：
  ```bash
  sudo firewall-cmd --permanent --add-port=5432/tcp && sudo firewall-cmd --reload   # openEuler/CentOS
  # 或
  sudo ufw allow 5432/tcp                                                          # Ubuntu
  ```

### 5.3 初始化数据库

把 `database/` 目录传到虚拟机（例如 WinSCP 或 `scp`），然后按顺序执行：

```bash
# 以 omm 管理员身份在 postgres 库执行：创建 course_app 用户和 course_mgmt 数据库
gsql -d postgres -p 5432 -U omm -f database/00_create_user_and_db.sql

# 以 course_app 身份执行业务对象和演示数据
gsql -d course_mgmt -p 5432 -U course_app -f database/01_schema.sql
gsql -d course_mgmt -p 5432 -U course_app -f database/02_seed_data.sql

# 验证
gsql -d course_mgmt -p 5432 -U course_app -f database/03_verify.sql
```

执行时会提示输入数据库密码。脚本中的示例密码是 `ChangeMe@2026`，建议在 `00_create_user_and_db.sql` 中改成自己的强密码，并同步修改 `.env`。

> 如果重复执行 `02_seed_data.sql` 出现唯一约束冲突，说明数据已经存在，可跳过；需要重建时先执行 `database/99_reset.sql`，再重新执行 01、02。

### 5.4 配置 .env

在项目根目录执行：

```powershell
copy .env.example .env
notepad .env
```

至少修改：

```dotenv
DB_HOST=192.168.56.101      # 改成你的 openGauss 虚拟机 IP
DB_PASSWORD=你的数据库密码
```

如果 openGauss 端口不是 5432，也修改 `DB_PORT`。密码包含 `#`、空格等特殊字符时，请用双引号包起来。

### 5.5 启动

Windows 双击 `deploy.bat`，或执行：

```bash
docker compose up -d --build
docker compose ps
```

首次构建会下载 npm 依赖，需要几分钟。后端镜像直接复用已经打好的 `backend/target/course-backend.jar`，所以构建前请确认该文件存在；如果不存在，先在 IDEA 的 Maven 面板执行 `package`，或在 `backend` 目录运行 `mvn package -DskipTests`。启动后访问：

**http://localhost:8088**

右上角出现绿色“openGauss 已连接”即表示 Spring Boot 已成功访问虚拟机数据库。

查看日志：

```bash
docker compose logs -f backend
docker compose logs -f frontend
```

验证接口：

```bash
curl http://localhost:8088/api/health
curl http://localhost:8088/api/stats/overview
```

### 5.6 停止

```bash
docker compose down
# 或双击 stop.bat
```

openGauss 数据在虚拟机中，不随 `docker compose down` 删除。

---

## 6. 本地开发

### 重启电脑后如何恢复

1. 打开 VMware，启动 openGauss 虚拟机；如果数据库没有自动启动，在虚拟机内用 `omm` 用户执行 `gs_om -t start`。
2. 在 Windows 上确认端口可达：
   ```powershell
   Test-NetConnection 192.168.100.31 -Port 26000
   ```
3. 双击项目根目录的 `start-all.bat`，它会打开两个窗口并启动：
   - 后端：`http://localhost:8080`
   - 前端：`http://localhost:5173`
4. 如果浏览器打开过早，等前端窗口显示 `Local: http://localhost:5173/` 后刷新即可。

> 前端依赖已经安装过时不需要再次 `npm install`；后端 jar 已存在时也不需要重新打包。

### 后端

需要 JDK 17 和 Maven。推荐直接用 IDE 打开 `backend/pom.xml`，或：

```bash
cd backend
mvn spring-boot:run
```

通过环境变量传入数据库信息，例如：

```bash
DB_HOST=192.168.56.101 DB_PORT=5432 DB_NAME=course_mgmt \
DB_USER=course_app DB_PASSWORD='ChangeMe@2026' mvn spring-boot:run
```

#### 在 IntelliJ IDEA 中运行

IDEA 不会自动读取项目根目录的 `.env`，需要做两步：

1. **导入 Maven 模块**：打开右侧 Maven 工具窗口 → 点击“Reload All Maven Projects”；或右键 `backend/pom.xml` → **Add as Maven Project**。如果运行时报 `Module 'opengauss-course-backend' not found`，就是这一步没完成。
2. **配置环境变量**：Run → Edit Configurations → 选中 `CourseManagementApplication`，在 **Environment variables** 中填入：

```text
DB_HOST=你的虚拟机IP;DB_PORT=你的端口;DB_NAME=course_mgmt;DB_USER=course_app;DB_PASSWORD=你的密码
```

同时确认 Module 选择 `opengauss-course-backend`，Project SDK 为 JDK 17。

如果不想配置 IDEA，也可以双击项目根目录的 `run-backend.bat`：它会自动读取 `.env`，然后运行已经打包好的 `backend/target/course-backend.jar`。

### 前端

```bash
cd frontend
npm install
npm run dev
```

Vite 默认把 `/api` 代理到 `http://127.0.0.1:8080`；如后端不在本机：

```bash
VITE_API_TARGET=http://192.168.56.1:8080 npm run dev
```

---

## 7. REST API 一览

所有业务接口返回统一结构：

```json
{ "code": 0, "message": "success", "data": {} }
```

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| GET | `/api/students?keyword=&page=1&size=10` | 学生分页查询 |
| GET | `/api/students/options` | 学生下拉选项 |
| GET | `/api/students/{id}` | 学生详情 |
| POST | `/api/students` | 新增学生 |
| PUT | `/api/students/{id}` | 修改学生 |
| DELETE | `/api/students/{id}` | 删除学生（级联成绩） |
| GET | `/api/courses?keyword=&page=1&size=10` | 课程分页查询 |
| GET | `/api/courses/options` | 课程下拉选项 |
| GET | `/api/courses/{id}` | 课程详情 |
| POST | `/api/courses` | 新增课程 |
| PUT | `/api/courses/{id}` | 修改课程 |
| DELETE | `/api/courses/{id}` | 删除课程（级联成绩） |
| GET | `/api/scores?keyword=&courseId=&semester=&page=1&size=10` | 成绩分页查询 |
| POST | `/api/scores` | 录入成绩 |
| PUT | `/api/scores/{id}` | 修改成绩 |
| DELETE | `/api/scores/{id}` | 删除成绩 |
| GET | `/api/stats/overview` | 总体统计 |
| GET | `/api/stats/distribution` | 成绩分布 |
| GET | `/api/stats/course-stats` | 课程统计 |
| GET | `/api/health` | 数据库健康检查（含版本、schema） |
| GET | `/api/ping` | 容器存活探针（不查数据库） |

---

## 8. Docker 封装说明

- **后端镜像**：先在 IDEA/Maven 中打包生成 `target/course-backend.jar`，再基于 `eclipse-temurin:17-jre-alpine` 封装运行镜像；以非 root 用户 `app` 启动。
- **前端镜像**：`node:20-alpine` 执行 `npm ci` 和 `vite build`，`nginx:1.27-alpine` 托管 `dist`。
- **反向代理**：浏览器只访问 8088；`/api` 由 Nginx 代理到 Compose 内部服务 `backend:8080`，前后端同源，无 CORS 问题。
- **健康检查**：后端用不访问数据库的 `/api/ping` 作为容器存活探针，前端等待后端健康后再启动；这样即使数据库暂时不可用，也能打开页面并看到红色提示。
- **数据库**：openGauss 不放入 Compose，因为实验环境已在虚拟机中完成数据库部署；后端通过 `.env` 中的 `DB_HOST` 访问它。

---

## 9. 常见问题

| 现象 | 排查方向 |
| --- | --- |
| `failed to connect to the docker API` | Docker Desktop 未启动，先启动并等待引擎就绪 |
| IDEA 报 `Module 'opengauss-course-backend' not found` | Maven 模块未导入；在 Maven 面板 Reload，或右键 `backend/pom.xml` → Add as Maven Project |
| IDEA 启动后连不上数据库 | IDEA 不会自动读取 `.env`；在 Run Configuration 的 Environment variables 中手动填入变量，或使用 `run-backend.bat` |
| 页面右上角“数据库未连接” | 看 `docker compose logs backend`；检查 `DB_HOST`、`DB_PORT`、账号密码 |
| `Connection refused` | openGauss 未监听、`listen_addresses` 未包含 VM IP、防火墙未放行 |
| `password authentication failed` | 密码不一致；确认 `password_encryption_type` 为 `sha256` 且使用官方 JDBC |
| `schema "course" does not exist` / 表不存在 | 未执行 `01_schema.sql`，或执行用户/schema 不对 |
| Docker 容器访问不到虚拟机 | Windows 先 `Test-NetConnection`；确认虚拟机网卡为桥接/仅主机可达；必要时检查 Windows 防火墙 |
| 端口被占用 | 修改 `.env` 中的 `WEB_PORT` / `BACKEND_PORT` |
| Maven/npm 下载慢 | Maven 已使用阿里云镜像；npm 可在 `.env` 设置 `NPM_REGISTRY=https://registry.npmmirror.com` 后重建 |
| 中文显示乱码 | 确认数据库编码为 UTF-8，文件使用 UTF-8 保存 |

---

> 本项目仅用于课程实验。示例密码 `ChangeMe@2026` 请在实际提交/部署前修改，并且不要把 `.env` 提交到公开仓库。
