# 智能法务管理系统（Smart Legal System）

> 面向企业法务与业务人员的一体化法务管理平台：**AI 法律助手（RAG 可溯源）+ 合同全生命周期 + 智能合同分析 + 法律知识中心 + 纠纷案件 + 管理后台**。
> 后端 **Java 21 + Spring Boot 4.2.1 + MyBatis-Plus + Apache Shiro + JWT + Apache POI**，数据库 **MySQL 8.0（本地开发）/ openGauss 7.0.0 LTS（测试与生产）**，前端 **Vue 3 + Element Plus**，移动端 **uni-app（HBuilderX）**。

---

## 一、目录约定（所有产出各归其位）

```
LegalSystem/
├── Java/                 后端 Java 项目（Spring Boot 4 + JDK 21 + Shiro + JWT + MyBatis-Plus + POI）
├── admin/                后端管理页面（Vue 3 + Vite + Element Plus，端口 5173）
├── pc/                   PC 电脑端用户页面（Vue 3 + Vite + Element Plus，端口 5174）
├── m/                    手机端 uni-app 项目（HBuilderX，H5 / App / 小程序 多端）
├── wx/                   微信小程序端配置与发行产物说明
├── app/                  Android 端打包说明与安装包归档
├── ios/                  iOS 端打包说明与安装包归档
├── h5/（H5/）              原型图（智能法务管理系统-原型图.html）
├── doc/                  文档（需求规格、详细设计、接口、数据库、测试、验收、环境说明 + 前端接口契约等）
├── sql/                  数据库脚本（建表、种子数据、法条导入脚本与生成 SQL）
├── deploy/               部署配置（Nginx 配置）
├── scripts/              启动/构建脚本（.bat，根目录同名 .lnk 可直接双击）
└── DataSource/           原始数据（合同范本 DOCX、法律法条 JSONL）
```

## 二、技术栈（实际落地版本）

| 层次 | 组件 | 版本 | 说明 |
|------|------|------|------|
| 运行时 | JDK | 21（LTS） | 满足需求基线 JDK 17/21 |
| 框架 | Spring Boot | 4.2.1 | 需求基线 Spring Boot 4 |
| 认证 | JWT (jjwt) | 0.12.6 | 无状态令牌，24h 有效期，退出/改密写入黑名单 |
| 权限 | Apache Shiro | 3.0.2 | Jakarta 版；JWT Realm + RBAC + 数据范围（SELF/DEPT/ALL） |
| ORM | MyBatis-Plus | 3.5.19 | 雪花 ID、逻辑删除、分页插件（MySQL / openGauss 双方言） |
| 文档处理 | Apache POI + PDFBox | 5.4.1 / 3.0.5 | DOCX/PDF 解析、审查报告与法律意见书生成（含水印）、Excel 台账导出 |
| 数据库 | MySQL 8.0 / openGauss 7.0.0 LTS | - | 标准 SQL、全小写下划线、无方言函数，`opengauss` profile 一键切换 |
| 缓存 | Redis 7（可选） | - | 未启用时自动降级为进程内缓存（本地开发无需安装 Redis） |
| 前端 | Vue 3 + Vite + Element Plus + Pinia | - | admin / pc 各一个独立工程 |
| 移动端 | uni-app（Vue 3）+ HBuilderX | - | m/ 一套代码输出 H5 / Android / iOS / 微信小程序 |

## 三、快速开始

### 1. 初始化数据库（MySQL 8.0）

```bash
# 方式 A（推荐，幂等）：双击根目录「初始化数据库.lnk」，或执行 scripts/init-db.bat
#   会自动：DROP + 重建库 → 建表 → 种子数据 → 导入 5.8 万条法条 → 结果校验
# 方式 B：手动执行（按顺序 4 步）
mysql -uroot -proot -e "DROP DATABASE IF EXISTS smart_legal_system; CREATE DATABASE smart_legal_system DEFAULT CHARACTER SET utf8mb4"
mysql -uroot -proot --default-character-set=utf8mb4 smart_legal_system < sql/smart_legal_system_init.sql
mysql -uroot -proot --default-character-set=utf8mb4 smart_legal_system < sql/seed_data.sql
python sql/import_law_data.py --exec          # 导入 5.8 万条官方法律法条（法律法规/行政法规/司法解释）
```

> 脚本口径：
> - `smart_legal_system_init.sql` 建表用 `CREATE TABLE IF NOT EXISTS`，索引统一放在文件**末尾**——重复执行只会在末尾报 `ERROR 1061 Duplicate key name`，**属无害**（表与索引都已存在），可直接继续执行后面的脚本。
> - `seed_data.sql` 是“重置演示数据”脚本：会清空业务表后重写种子数据，但**只清理种子法条（id 段 3e17），不会删掉导入的 5.8 万条法条**。
> - 想彻底重置就按方式 A（或方式 B 的第一条 DROP 语句）。
> - 单独跑 `python sql/import_law_data.py --exec` 也能自愈：库为空时会自动补执行建表 + 种子数据脚本再导入法条；库里只有部分表时打印补执行指引而不是抛 MySQL `1146`。

### 2. 启动后端（端口 8080，接口前缀 `/api/v1`）

```bash
cd Java
mvn spring-boot:run                                        # 默认 MySQL（root/root）
mvn spring-boot:run -Dspring-boot.run.profiles=opengauss   # 切换 openGauss
```

启动成功标志：`Tomcat started on port 8080 (http) with context path '/api/v1'`
健康检查：<http://localhost:8080/api/v1/system/health>

### 3. 启动前端

```bash
cd admin && npm install && npm run dev     # 管理后台 http://localhost:5173
cd pc    && npm install && npm run dev     # PC 用户端 http://localhost:5174
```

两端的 Vite 均已配置 `/api` → `http://localhost:8080` 代理，无需处理跨域。

### 4. 手机端 H5（可选，HBuilderX + 手机浏览器）

1. HBuilderX →「文件 → 打开目录」→ 选 `m` 目录（`D:\实训项目\LegalSystem\m`）；
2. 菜单「运行 → 运行到浏览器 → Chrome」，终端输出 `Local: http://localhost:5175`、`Network: http://<电脑IP>:5175`；
3. 手机与电脑连同一 Wi-Fi，手机浏览器打开 `http://<电脑IP>:5175`，用 `zhangsan / 123456` 登录；
4. 后端地址自动为「手机当前访问的主机」+ `:8080/api/v1`，无需改代码；端口不是 8080 时加 `?baseUrl=http://IP:端口/api/v1`。

> H5 端口 5175（避开 admin 5173 / pc 5174，且 `host=0.0.0.0`）。详细步骤、防火墙放行命令、功能操作指引见 **`doc/使用说明.md`**。
> Android/iOS 安装包与微信小程序的打包方式另见 `app/README.md`、`ios/README.md`、`wx/README.md`（本次演示不使用）。

### 5. 默认账号（密码均为 `123456`）

| 账号 | 角色 | 说明 |
|------|------|------|
| `admin` | ADMIN 系统管理员 | 管理后台、用户与知识库维护、全部数据 |
| `zhangsan` | USER 普通用户 | 起草合同、提交审批、纠纷上报、AI 咨询 |
| `lisi` | USER 普通用户 | 同上（演示多账号） |
| `wangwu` | MANAGER 业务部门负责人 | **审批合同（通过/驳回）**、用印签署、全部数据 |
| `zhaoliu` | SEAL_ADMIN 印章管理员 | 用印签署（历史角色保留兼容） |

> 角色体系说明：当前采用「**普通用户（USER）+ 业务部门负责人（MANAGER）**」双角色协作模式——普通用户起草提交合同，业务部门负责人审批；历史角色编码（LEGAL / LEGAL_DIR）仍在 `sys_role` 表保留兼容旧数据，但演示账号不再分配。
> 口令策略：新注册/改密要求 **≥ 8 位且包含大写字母、小写字母、数字、特殊字符中的三类**；连续 5 次登录失败锁定 30 分钟。

### 6. 最近更新（2026-12-25）

- **角色体系与审批流重构**：简化为「普通用户 + 业务部门负责人」双角色；审批流改为单步（提交后生成「业务部门负责人审批」节点，原按金额分级的三步流程取消）；`approve()` / `sign()` 增加严格角色校验，无权返回 `100403` 友好提示。
- **手机端新增管理员「用户管理」**：`pages/admin/users`——创建用户（可分配角色）、搜索列表、角色分配、重置密码、启用/禁用；后端新增 `POST /admin/users`（`Rbac.requireAdmin()` 拦截）。
- **手机端合同详情新增审批操作**：角色匹配当前待办步骤时显示「通过 / 驳回」按钮与意见输入。
- **全站视觉精修（律政蓝金）**：PC 端全局样式升级（渐变按钮/卡片悬浮/KPI 动效）、工作台欢迎横幅、顶栏金点导航指示；修复 plain 按钮蓝底蓝字可读性问题；手机端 hero 渐变与页面入场动画；清理界面上的技术栈说明类文字。
- **修复真机 H5 跨域网络异常**：新增 Servlet 级 `CorsFilter`（order=5，优先于 Shiro 过滤器），浏览器 OPTIONS 预检不再被认证拦截返回 401。
- **修复**：`AuthService.buildLoginUser()` 不再将非管理员强制覆盖为 USER 角色（历史遗留，曾导致角色不生效）。

## 四、功能模块与实现位置

| 编号 | 模块 | 后端实现 | 前端页面 |
|------|------|----------|----------|
| M1 | 工作台与个人中心 | `module/workbench`、`module/sys`（`AuthController`） | pc `/workbench`、`/profile`，m 工作台/我的 |
| M2 | AI 法律助手（RAG 溯源） | `module/ai`：`HybridRetriever`（BM25 + TF-IDF 余弦 + 图谱 + RRF）、`CitationValidator`、`LlmClient`、`AiChatService` | pc `/ai-assistant`（SSE 流式）、m AI 助手（同步） |
| M3 | 合同全生命周期 | `module/contract`：`ContractService`（起草/版本/**单步审批（业务部门负责人）**/用印/归档）、`TemplateService`、`PerformanceService` | pc `/contracts`、`/contracts/draft`、`/contracts/:id`、`/performances`；m 合同列表/详情（含审批操作） |
| M4 | 智能合同分析 | `ContractReviewService`（规则引擎 + 法条关联）、`ClauseDiffUtil`（条款对齐 + 数值校验）、`ContractReportService`（POI 报告/Excel） | pc 合同详情页（风险清单、版本比对、导出报告） |
| M5 | 法律知识中心 | `module/knowledge`：`KnowledgeService`（BM25 排序、图谱一层展开、停用过滤） | pc `/knowledge`，m 知识查询 |
| M6 | 纠纷与法律审核 | `module/dispute`：`DisputeService`（分级、防重复、意见书导出） | pc `/disputes` |
| M7 | 管理后台与系统集成 | `AdminUserController`、`AdminKnowledgeController`、`AdminStatsController`、`TemplateController`（admin 部分）；手机端管理员复用 `/admin/users` 系列（创建用户/角色/状态/重置密码） | admin 全部页面；m `pages/admin/users`（仅 ADMIN 可见入口） |

## 五、安全策略实现对照

| 需求条目 | 实现 |
|----------|------|
| JWT 无状态认证 + Shiro 鉴权 | `JwtUtil` + `JwtRealm` + `JwtTokenFilter`（Shiro 过滤器链，除登录/注册/健康检查/上传静态访问外全部拦截） |
| 口令安全 | BCrypt 散列存储（`PasswordUtil`），强度校验（三类字符且 ≥8 位） |
| 防暴力破解 | 连续 5 次失败锁定 30 分钟（`AuthService`） |
| 防越权 / ID 遍历 | 合同、AI 会话、纠纷案件均校验归属与数据范围，越权写入审计日志（`AuditService.recordForbidden`） |
| 防 SQL 注入 | MyBatis-Plus 参数化预编译，`LIKE` 均使用参数绑定（`last("LIMIT n")` 仅追加常量） |
| 文件上传校验 | 扩展名白名单（docx/pdf/txt/md）+ MIME 校验 + 单文件 ≤ 20MB + 随机文件名存储 |
| 审计留痕 | `sys_audit_log` 记录登录、导出、审批、越权、知识库维护等关键操作，日志摘要自动脱敏（不记录密码） |
| AI 安全边界 | 模型密钥仅服务端环境变量注入（`LLM_API_KEY`），`/ai/config` 只返回是否启用；回答引用必须回查法条原文，未命中的引用自动剔除 |

## 六、与需求文档的差异说明（已在实现中落地）

| 项 | 需求文档口径 | 本次实现 | 说明 |
|----|--------------|----------|------|
| 后端版本 | Spring Boot 4 / JDK 17 或 21 | **Spring Boot 4.2.1 + JDK 21** | 已达基线（旧仓库的 2.7.18/Java 8 未沿用） |
| Shiro | 1.13.0 | **Shiro 3.0.2** | Spring Boot 4 为 Jakarta 命名空间，Shiro 1.x 不可用；starter 自动配置与本项目手工装配冲突，已在 `LegalApplication` 排除 |
| JWT | jjwt 0.9.1 | **jjwt 0.12.6** | 0.9.1 依赖 JDK 11+ 已移除的 `javax.xml.bind`，无法在 JDK 21 生成令牌 |
| MySQL 驱动 | mysql-connector-java 8.0.33 | **mysql-connector-j（BOM 管理）** | 新坐标，功能等价 |
| openGauss 驱动 | 3.1.0 | **6.0.6-og** | 适配新版本服务端；URL：`jdbc:opengauss://host:5432/smart_legal_system?currentSchema=public` |
| 检索 | Lucene BM25 + 向量 | **内置 BM25 + TF-IDF 余弦 + 图谱 + RRF** | 无额外依赖、跨库一致；`TextSimilarity` 提供 BM25(k1=1.5,b=0.75) 与余弦相似度，可平滑替换为 Lucene |
| 向量语义检索 | 语义向量 | TF-IDF 余弦近似 | 未接入 embedding 服务；接口预留（`HybridRetriever` 第二路） |
| OCR | 扫描件 OCR 提取 | 文本型 PDF/DOCX 解析，扫描件**明确拒识并提示重传** | 符合「扫描件模糊/缺页时拒识」异常边界 |
| Redis | 必须 | **可选**（`legal.redis-enabled`，默认 false 走进程内缓存） | 本地无需安装 Redis 即可跑通 |
| 接口前缀 | 文档 `/api/v1`，运行说明 `/api` | **统一 `/api/v1`** | context-path、前端基址、Nginx 全部对齐 |
| 新增表 | 15 表 | 17 表 | 新增 `biz_contract_template`（范本）、`biz_contract_approval`（分级审批） |
| 数据库名 | `intelligent_legal` | **`smart_legal_system`** | 旧项目 `IntelligentLegalSystem` 也用 `intelligent_legal`，容易混库；本项目库名与后端 artifact（`smart-legal-system`）保持一致，MySQL 与 openGauss 同步改名 |

## 七、部署（Nginx + openGauss）

```bash
# 构建
cd Java && mvn clean package -DskipTests          # 产出 Java/target/smart-legal-system.jar
cd admin && npm run build                          # 产出 admin/dist
cd pc && npm run build                             # 产出 pc/dist

# 部署
nohup java -jar smart-legal-system.jar --spring.profiles.active=opengauss > legal.log 2>&1 &
```

- Nginx 配置见 `deploy/nginx.conf`（含 `/api/v1` 反代、SSE 关闭缓冲 `proxy_buffering off`、上传上限 25m）；
- openGauss 环境变量：`OPENGAUSS_HOST/PORT/USER/PASSWORD`，接口 `JWT_SECRET`、`LLM_API_KEY` 走环境变量注入；
- 数据库脚本为标准 SQL，`gsql -d smart_legal_system -f sql/smart_legal_system_init.sql` 可直接执行。

## 八、文档索引（doc/）

| 文档 | 说明 |
|------|------|
| 智能法务管理系统需求规格说明书.docx | 需求基线（V2.0） |
| 智能法务管理系统-详细设计文档.docx | 架构与模块详细设计 |
| 智能法务管理系统-接口文档.docx | RESTful 接口规范 |
| 智能法务管理系统-数据库文档.docx | 数据库设计与 DDL |
| 智能法务管理系统-测试文档.docx | 测试策略与用例 |
| 智能法务管理系统-验收清单.docx | 验收对照表 |
| 智能法务管理系统-环境与技术栈说明.docx | 环境口径唯一来源 |
| **前端接口契约.md** | 前后端联调契约（本次实现落地版，含全部接口字段） |
| **使用说明.md** | 运行步骤 + 手机 H5 调试（只用手机浏览器方式）+ 各功能操作指引 |
| **智能法务管理系统-运行说明.md** | 运行与部署操作手册（本次实现落地版） |

## 九、常见问题

| 现象 | 处理 |
|------|------|
| 后端启动报 `Port 8080 was already in use` | 已有后端在跑（常见：上一次的 jar 或 dev 窗口没关）。处理：双击根目录**「停止全部服务.lnk」**（`scripts/stop-all.bat`，一键清 8080/5173/5174）；「启动后端(8080).lnk」也会先检测端口并询问是否结束占用进程；手动则 `netstat -ano \| findstr :8080` → `taskkill /F /PID <PID>` |
| 登录后接口 100401 | token 过期（24h）或已退出；重新登录即可 |
| AI 回答提示"依据不足" | 知识库未检索到相关法条，补充问题事实或检查 `kb_law_article` 是否启用 |
| AI 使用本地规则生成 | 未配置 `LLM_ENABLED=true` / `LLM_API_KEY`，系统自动降级（`/api/v1/ai/config` 可查当前模式） |
| 上传 DOCX 报解析失败 | 旧 `.doc` 二进制格式不支持，请另存为 `.docx`；加密 PDF 需先解密 |
| 扫描件比对报 200002 | 扫描件无文本层，系统按规则拒识，请上传文字版 PDF/DOCX |
| 前端接口 404 | 确认后端 `context-path=/api/v1`、前端请求前缀 `/api/v1`、Nginx 反代配置一致 |
| 建表脚本报 `ERROR 1061 Duplicate key name 'idx_xxx'` | 索引已存在（MySQL 无 `CREATE INDEX IF NOT EXISTS`）；脚本已把索引统一放到文件末尾，报错时 17 张表与 28 个索引都已完整，**无害**，继续执行后续脚本即可；想彻底重来用 `scripts/init-db.bat`（先 DROP） |
| 法条只剩 18 条（5.8 万条没了） | 旧版 `seed_data.sql` 会清空法条表，已修正为只清种子段；执行 `python sql/import_law_data.py --exec` 重新导入即可 |
| 导入法条报 `ERROR 1146 Table 'smart_legal_system.kb_law_article' doesn't exist` | 说明库已 DROP 但没建表（或只建了空库）。直接重跑 `python sql/import_law_data.py --exec`（空库会自动补建表 + 种子数据），或双击「初始化数据库.lnk」一次做完 |
