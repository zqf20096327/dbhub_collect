# Wepollo — Apollo 配置中心达梦 DM8 适配版

[English / Upstream Apollo](https://github.com/apolloconfig/apollo) | [完整部署手册（单机 & 集群）](README-DM.md)

**Wepollo** 是基于 [Apollo](https://github.com/apolloconfig/apollo) 官方 `2.1.0` 及后续发布版本构建的**达梦数据库（Dameng DM8）专用适配发行版**。

> [!NOTE]
> 本仓库仅做**达梦 DM8 数据库适配与部署脚本封装**，**所有源码包名、Maven 坐标、启动包名称、配置项及库表结构均与官方 Apollo 保持 100% 一致**。现有 Apollo 客户端无需修改业务代码，平滑替换即可。

---

## 版本分支对照

本仓库仅保留达梦 DM8 适配版本，每个官方版本对应一个独立分支（默认分支 `main` 与最新适配版 `2.5.3-dm` 保持同步）：

| 分支 | 对应 Apollo 版本 | JDK 要求 | Spring Boot | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| **`main`** | `2.5.3` | JDK 8+ | `2.7.x` | 默认分支，同步最新达梦适配版（`2.5.3-dm`） |
| **`2.5.3-dm`** | `v2.5.3` | JDK 8+ | `2.7.x` | 含 2.5.x 增量配置同步等特性 |
| **`2.4.0-dm`** | `v2.4.0` | JDK 8+ | `2.7.11` | 含 `AccessKey.Mode`、`ConsumerToken.RateLimit`、审计日志表，已在 DM8 实测验证 |
| **`2.3.0-dm`** | `v2.3.0` | JDK 8+ | `2.7.11` | 含 `Cluster.Comment` 及审计日志表 |
| **`2.2.0-dm`** | `v2.2.0` | JDK 8+ | `2.7.11` | 含 `AuditLog` / `AuditLogDataInfluence` 审计日志表 |
| **`2.1.0-dm`** | `v2.1.0` | JDK 8+ | `2.5.x` | 2.1.x 稳定达梦适配版，已在 DM8 实测验证 |

---

## 核心达梦 DM8 适配项

1. **标准达梦驱动**：通过 Maven 引入 `com.dameng:DmJdbcDriver18:8.1.3.140`，打包直接内置，无需手工外挂驱动。
2. **自定义 Hibernate 达梦方言**：新增 `DamengDialect`、`DamengIdentityColumnSupport`、`DamengGetGeneratedKeysDelegate`，解决 DM8 自增主键回填、分页及保留字兼容问题。
3. **大小写敏感与软删除适配**：全部实体 `@Where` / `@SQLDelete` 双引号化；批量软删除与原生反引号 SQL 统一改造为达梦兼容的 JPQL（移除 MySQL 专属 `UNIX_TIMESTAMP(NOW(4))`）。
4. **达梦空字符串即 NULL 兼容**：
   - `InstanceConfigAuditUtil` 空 `dataCenter` 自动兜底 `"default"`，避免客户端未配 `idc` 时实例列表为空；
   - `Item` 支持空值配置与文本模式多行注释/空行；
   - `BaseEntity` 兜底 `dataChangeCreatedBy`，`PortalConfig` 兼容达梦 JSON 字符串读取。
5. **专属 Profile 与连接池保活**：新增 `application-dm.yml`（HikariCP 达梦探活 `SELECT 1` 与保活参数），并将三服务默认数据源 Profile 从 `mysql` 切换为 `dm`。
6. **开箱即用部署套件**：内置对应版本的达梦建表 SQL（`scripts/sql/dm/`）、一键打包脚本（`scripts/dm/build-dm.sh`）、启停脚本（`scripts/dm/start.sh` / `stop.sh`）及脱敏配置模板（`scripts/dm/conf/`）。

---

## 快速开始

### 1. 拉取目标版本分支

```bash
# 拉取默认最新版（2.5.3-dm）
git clone https://github.com/MikoYeah/Wepollo.git

# 或按需拉取指定版本分支（例如 2.4.0-dm）
git clone -b 2.4.0-dm https://github.com/MikoYeah/Wepollo.git
cd Wepollo
```

### 2. 初始化达梦 DM8 数据库

在达梦 DM8 中创建 `ApolloConfigDB` 与 `ApolloPortalDB`（大小写敏感 Schema），依次执行对应分支下的建表脚本：

- `scripts/sql/dm/apolloconfigdb.sql`
- `scripts/sql/dm/apolloportaldb.sql`

> [!IMPORTANT]
> 执行后请将 `ApolloConfigDB."ServerConfig"` 中的 `eureka.service.url` 修改为实际的 ConfigService 地址（集群模式用英文逗号分隔）。

### 3. 编译打包

推荐使用 JDK 8 构建独立发布包（输出到 `dist/apollo-dm-<version>.tar.gz`）：

```bash
./scripts/dm/build-dm.sh
```

### 4. 配置与启动

解压发布包后，修改 `conf/{configservice,adminservice,portal}/` 下的达梦数据库连接信息与地址，执行：

```bash
# 单机启动全部三件套
./scripts/start.sh

# 或集群按节点角色分别启动
./scripts/start.sh configservice adminservice
./scripts/start.sh portal
```

默认 Portal 地址：`http://<host>:8070`，默认账号：`apollo / admin`。

更详细的单机部署、高可用集群部署、Nginx 反向代理、客户端平滑接入与常见排错说明，请参阅 **[完整部署手册 README-DM.md](README-DM.md)**。

---

## 开源协议与致谢

本项目基于 [apolloconfig/apollo](https://github.com/apolloconfig/apollo) 进行达梦数据库（DM8）适配，遵循原项目 [Apache License 2.0](LICENSE) 开源协议。
