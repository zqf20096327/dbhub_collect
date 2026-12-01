# xinchuang-adapt-demo

信创迁移适配演练仓库：把一套 x86 + MySQL 的 Spring Boot 应用迁到麒麟 ARM + 达梦 DM8，保留源系统、目标系统和完整改造记录。

范围只覆盖应用层适配：SQL 改造、jar 包兼容、native 库与运行期失败案例的 ARM 适配、部署调试。不做主机加固、等保、交换机配置和底层内核调优。

## 目录

| 目录 | 内容 |
| --- | --- |
| `demo-springboot-x86-mysql/` | 源系统：麒麟 x86 + MariaDB/MySQL，90 个迁移场景，带 x86 native 演示库 |
| `demo-springboot-arm-dm8/` | 目标系统：麒麟 ARM + 达梦 DM8，源码、native 库、ARM 构建脚本、场景数据 |
| `docs/` | 迁移过程记录、报错场景对比、SQL 语法对照、启动排障清单 |
| `deliverables/` | 第 0 周环境核验与安装记录（早期快照，端口/场景数等信息以本 README 为准） |
| `scripts/` | systemd 服务单元、DM8 初始化脚本、一键健康检查 |

## 两套应用

### 源系统：`demo-springboot-x86-mysql`

- Spring Boot 2.7.18 / Java 8 / Thymeleaf
- 90 个场景：36 条系统类（x86→ARM）+ 54 条数据库类（MySQL→DM8）
- x86 native 库、运行期失败案例、SQL 控制台
- 默认端口 8080，健康检查 `/api/health`

### 目标系统：`demo-springboot-arm-dm8`

由源系统迁移而来，业务逻辑不变，差异由适配层吸收：

- MySQL → 达梦 DM8：`db/SqlDialectService` 只在达梦模式下改写必须改的语法；MySQL 模式 SQL 原样执行
- x86_64 → aarch64：native 库按 `os.arch` 选择，随 jar 打包并解压到临时目录，不依赖共享目录
- 运行期失败案例 R1–R4、legacy JNI、外部 helper 均已适配 ARM，可正常执行
- 默认端口 8081，健康检查 `/api/health`

两套应用共用一份 `scenarios.json`。控制台为 MySQL / DM8 双栏，各自按钮按本框原文执行；点击预置语句或场景卡片会同时填入 MySQL 原文和改写后的 DM8 SQL。

## 本地构建

需要 JDK 8 和 Maven。

```bash
# 源系统
cd demo-springboot-x86-mysql
mvn -q -DskipTests clean package
java -jar target/demo-springboot-x86-mysql.jar

# 目标系统
cd ../demo-springboot-arm-dm8
mvn -q -DskipTests clean package
APP_DB_PASSWORD='<实际口令>' java -jar target/demo-springboot-arm-dm8.jar
```

目标系统通过配置切换数据库，业务代码零改动：

```yaml
app:
  db:
    type: dm8                 # mysql | dm8
    url: jdbc:dm://127.0.0.1:5236
    username: SYSDBA
    password: ${APP_DB_PASSWORD}
    driver-class-name: dm.jdbc.driver.DmDriver
```

达梦驱动 `lib/DmJdbcDriver8.jar` 已随仓库提供，以 `system` 作用域引入，打包时需要 `includeSystemScope`。真实口令不要写进 `application.yml` 或提交到仓库。

## 页面与接口

| 路径 | 说明 |
| --- | --- |
| `/` | 总览：架构、数据库类型、场景数、五张表行数 |
| `/scenarios` | 90 个迁移场景，可按系统类/数据库类筛选 |
| `/x86` | native 库按架构选择的结果 |
| `/runtime` | 运行期失败案例，可逐个执行 |
| `/mysql` | MySQL / DM8 双栏 SQL 控制台与方言对照 |
| `/db` | 五张业务表的真实查询与 SQL 改写对照（目标系统） |
| `/api/health` | 健康检查：架构、JDK、库类型、场景数 |

完整接口表见 `demo-springboot-arm-dm8/README.md`。

## 本机演练端口

| 服务 | 宿主机端口 | 虚拟机内端口 | 说明 |
| --- | --- | --- | --- |
| `demo-springboot-x86-mysql`（kylin-x86） | 11080 | 8080 | 源系统 |
| `demo-springboot-x86-mysql`（kylin-arm） | 12080 | 8080 | x86 包直接部署 ARM 的复现案例，启动时关闭 native 自检 |
| `demo-springboot-arm-dm8`（kylin-arm） | 12081 | 8081 | 迁移后的目标系统 |
| 达梦 DM8 | 4236 / 5236 | 5236 | dmap / 数据库实例 |

一键检查两台应用：

```bash
./scripts/check.sh
```

## 文档导航

- `docs/迁移过程记录.md`：从达梦实例重建到双库并存验证的完整过程
- `docs/迁移报错场景对比.md` + `docs/迁移报错对比/index.html`：56 条场景对照与可筛选页面
- `docs/MySQL到达梦DM8语法对照表.md`：分页、函数、类型、DDL、JDBC 等改写对照与实测结果
- `docs/ARM全场景适配改造记录.md`：native 库、helper、硬编码路径、指令集识别的 ARM 改造
- `docs/复现记录-x86主程序直接部署到ARM启动失败.md`：真实 failed 案例复现
- `docs/麒麟SpringBoot启动常见报错排查清单.md`：启动类、native、配置、数据库报错排查

## 部署脚本

```bash
# 打包并部署目标系统到 ARM
mvn -q -DskipTests clean package
scp target/demo-springboot-arm-dm8.jar kylin-arm:/opt/demo-springboot-arm-dm8/
scp scripts/demo-springboot-arm-dm8.service kylin-arm:/etc/systemd/system/
ssh kylin-arm "systemctl daemon-reload && systemctl enable --now demo-springboot-arm-dm8"
```

`scripts/dm8-init-test.sql` 是达梦测试用户初始化脚本，执行前按实际环境修改口令。
