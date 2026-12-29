**软件工程课程设计 · 第三组**

| 项目名称 | 东软云医院管理系统 |
| --- | --- |
| 文档名称 | 项目介绍与运行指南 |
| 日期 | 2026 年 12 月 28 日 |
| 组长 | 何宇轩 |
| 组员 | 吴江、何睿、贾钧翔、张艺楷、邸鑫业 |
| 版本 | 4.1.0 |

<div style="break-after:page;page-break-after:always"></div>

# 东软云医院管理系统 · HIS 4.1

从患者手机挂号到药房发药，跟着**同一张就诊单**看清一次门诊怎样跨岗位流转。患者在手机上查看下一步，护士和医生在工作台接力，检查、检验、收费与药房各自处理经授权的业务。管理人员可以回查每一步的状态、费用和经办记录。

[下载 4.0.0 历史演示版](https://github.com/Mason1035/dongruan-his/releases/download/v4.0.0/dongruan-his-4.0.0.zip) · [五分钟演示](答辩演示卡.md) · [项目合订本](docs/东软云医疗实训文档合订本.pdf) · [需求矩阵](docs/需求追踪矩阵.xlsx) · [部署指南](deploy/README.md) · [域名与 IP 双入口](deploy/HTTPS.md) · [源码导航](#工程和教学约束)

> 本项目用于课程实训。患者、医护身份和诊疗记录均为模拟数据，缴费、退款及发药只在演示系统内生效。请勿接入真实患者信息，或用于临床诊疗和实际结算。

![门诊医生工作台，左侧是就诊队列，中间是本次病历和分诊信息，右侧可查本次病情、历史病历和就诊动态](docs/screenshots/clinic.png)

## 一次门诊如何流转

| 阶段 | 操作人 | 可核对的结果 |
| --- | --- | --- |
| 预约与到院 | 患者、挂号窗口 | 按时段查号，模拟付款后取得凭证，到院报到进入候诊队列。 |
| 分诊与接诊 | 护士、门诊医生 | 核对就诊卡，记录分诊信息，查看诊前自述和获准的既往病历，保存本次诊断。 |
| 医技与回诊 | 患者、检查、检验、处置岗位 | 缴费后执行项目，按岗位提交和复核。患者只能看到已发布报告，回原诊室沿用原就诊号。 |
| 处方与取药 | 医生、药师、患者 | 审方、调配、复核、发药。驳回会退回原款并释放预留库存，重开后按新方提示下一步。 |
| 结诊与复核 | 医生、收费窗口、管理员 | 查看随访回复、收退流水和批次变动，按发生日核对净收。 |

<p align="center">
  <img src="docs/screenshots/patient.png" width="30%" alt="患者服务入口与免登录查看号源">
  <img src="docs/screenshots/records.png" width="30%" alt="健康时间轴中同项同单位的已发布检验记录">
  <img src="docs/screenshots/night.png" width="30%" alt="夜间大字模式中不可合并比较的原因">
</p>

患者端支持家庭代办、切卡、候诊提醒和健康时间轴。上图来自浏览器移动视口，依次展示查号入口、历史检验对照、夜间模式下的比较限制。

## 快速开始

**只体验服务**　安装 JDK 17，下载并完整解压[4.0.0 历史演示版](https://github.com/Mason1035/dongruan-his/releases/download/v4.0.0/dongruan-his-4.0.0.zip)。在解压目录中，macOS 运行 `启动东软云医疗.command`，Windows 运行 `启动东软云医疗.cmd`。其他系统可在程序目录运行下列命令。

```sh
java -jar dongruan-his.jar --spring.profiles.active=local --server.address=127.0.0.1 --server.port=8096 --his.sample=true
```

启动完成后，打开[本机服务大厅](http://127.0.0.1:8096/)。按[演示指南](演示指南.md)选择仅适用于本地样例库的身份。使用不同浏览器配置文件分别登录各岗位，便于对照同一就诊单。重启会重建 H2 内存库。默认无需安装 MySQL 或配置 DeepSeek。

**从源码运行**　准备 JDK 17、Maven 3.9、Node.js 24 和 npm，在 macOS 或 Linux 的终端运行以下命令。

```sh
git clone https://github.com/Mason1035/dongruan-his.git
cd dongruan-his
bash scripts/build.sh
java -jar his-outpatient/target/dongruan-his.jar --spring.profiles.active=local --server.address=127.0.0.1 --server.port=8096 --his.sample=true
```

运行包默认使用 `8096` 端口。直接运行 JAR 且不指定端口时，应用默认使用 `8092`。

| 本机页面 | 用途 |
| --- | --- |
| [服务大厅](http://127.0.0.1:8096/) | 选择入口 |
| [患者服务](http://127.0.0.1:8096/patient) | 移动网页、就诊卡、代办、挂号、缴费、报告、院内导览 |
| [医护工作台](http://127.0.0.1:8096/workbench) | 挂号收费、护士分诊、门诊医生、三类医技、药房 |
| [管理中心](http://127.0.0.1:8096/admin) | 运营汇总、分时排班、目录、临床模板、补卡、工号和审计 |
| [候诊大屏](http://127.0.0.1:8096/#/screen) | 公开号码、状态、科室、诊室和叫号时间 |

## 分步构建与回归

使用 JDK 17、Maven 3.9、Node.js 24 和 npm。先构建 Vue，再构建后端。Mac 或 Linux 可用 `bash scripts/build.sh`，也可以在工程根目录逐步执行。

```sh
cd web
npm ci --no-audit --no-fund
npm run build
cd ..
mvn -B -ntp clean verify
java -jar his-outpatient/target/dongruan-his.jar --spring.profiles.active=local --server.address=127.0.0.1 --server.port=8096 --his.sample=true
```

修改前端时在 web 目录使用 `HIS_API=http://127.0.0.1:8096 npm run dev`。本机 local 仅绑定回环地址，重启重建 H2 样例库。请勿把内置演示凭据、临时库、截图中的授权码用在真实环境。

[浏览器回归](e2e/README.md)使用本机独立样例库，会建卡、改排班、模拟收费和发药。版本为 4.1.0，最高迁移为 4.1.0。升级旧库前阅读[部署手册](deploy/README.md)，不同环境的验证范围见[门诊流程与验收](门诊流程与验收.md)。

## 文档与验收

[10 册文档与 9 张系统图索引](docs/README.md) · [下载完整文档包](https://github.com/Mason1035/dongruan-his/releases/download/v4.0.0/dongruan-his-docs-4.0.0.zip) · [可编辑系统图](docs/图源/东软云医疗系统图.drawio) · [第三组分工](立项与分工表.md)

| 阅读目的 | 入口 |
| --- | --- |
| 从需求看到验收条件 | [需求规格说明书](docs/分册/02%20门诊信息系统软件需求规格说明书.pdf) · [需求与依赖](docs/分册/09%20需求与依赖.pdf) · [需求追踪矩阵](docs/需求追踪矩阵.xlsx) |
| 看懂模块边界与数据流 | [用例与业务流程](docs/分册/03%20用例图与业务流程图.pdf) · [概要设计](docs/分册/04%20概要设计说明书.pdf) · [详细设计](docs/分册/05%20详细设计说明书.pdf) · [设计与约束](docs/分册/10%20设计与约束.pdf) |
| 重现测试与现场答辩 | [测试报告](docs/分册/06%20测试计划与测试报告.pdf) · [门诊流程与验收](门诊流程与验收.md) · [部署手册](docs/分册/07%20部署与运行手册.pdf) · [答辩材料](docs/分册/08%20答辩材料.pdf) |

解压文档包后，直接用浏览器打开 [需求与设计索引.html](docs/需求与设计索引.html)。保留同目录中的分册和图源，即可离线按功能、优先级或组员检索 36 项需求，从验收编号跳到对应页码，并查看实现和测试文件的路径。GitHub 网页只展示 HTML 源文件。

<details>
<summary>查看跨岗位业务流程图</summary>

![门诊各岗位从挂号、接诊、医技、回诊到药房的交接](docs/图源/03%20岗位交接泳道.png)

[查看全部 9 张系统图](docs/图源/)

</details>

## 工程和教学约束

| 目录与导读 | 模块职责 |
| --- | --- |
| [his-common](his-common/README.md) | 角色、领域模型、RestBean、原生 MyBatis 映射及通用校验 |
| [his-drugstore](his-drugstore/README.md) | 多批次库存、处方预留、近效期先出、发退药及批次流水 |
| [his-outpatient](his-outpatient/README.md) | Spring Boot 3.5.14 启动、三端鉴权、预约与报到、门诊状态、模拟支付、运营、助手和集成测试 |
| [web](web/README.md) | Vue 3、TypeScript、Vite、Pinia、Vue Router、Element Plus、Axios、Three.js 院内导览与二维降级 |
| [deploy](deploy/README.md) | 单机 MySQL 8、systemd 与 Nginx 模板，建库、升级及只读检查脚本 |
| [scripts](scripts/README.md) | 从源码构建 JAR，或在 macOS 和 Windows 启动本机演示 |
| [e2e](e2e/README.md) | 用独立样例库验证多岗位流程、移动端和异常场景 |
| [docs](docs/README.md) | 按课程分册查需求、设计、测试和系统图 |
| [文档规范](文档规范/README.md) | 第三组封面信息、Word 模板与不同文件格式的排版示例 |

按项目要求升级 JDK 17、Spring Boot 3 和 Vue 3。保留 Maven 三模块与 19 个原生 MyBatis Mapper，身份与部分运营查询使用 JdbcTemplate。MySQL 从 15 张业务表扩展为 73 张。2.0 增加账号、授权、审计、知识库、服务设置、已读位置、分时预约、合并支付与医嘱附页。2.1 增加登录会话、药品批次及流水、临床模板、半天限额、现场号归属和目录停用记录。3.0 系列新增 15 张表，覆盖预约、凭证、临床、采购、交班、服务文档与助手配置。3.0.8 增加独立的诊前自述表。4.0 在原有 48 张表上增加 24 张业务表，保留原就诊号和收款流水。4.1 增加一张关联就诊卡的防重表。Flyway 升级库另有一张迁移记录表。药房与门诊共享事务和进程。三个入口分别有登录、布局、导航和授权边界，前端共用一份构建产物。

框架起点和部分字典、映射来自 [ForestWords/NEUCloud-Healthcare](https://github.com/ForestWords/NEUCloud-Healthcare)（Apache-2.0）。改造范围及许可保留在 [NOTICE](NOTICE) 和 [LICENSE](LICENSE)。

## 4.1 建卡、咨询和药房验收

| 入口 | 操作与边界 |
| --- | --- |
| 患者服务 → 自助建卡 | 用虚构的 18 位身份证号，核对自动带出的性别和周岁。窗口初诊采用相同校验。系统校验号码规则，无法核实真实身份。只保存带密钥的防重摘要。旧卡仍可登录。 |
| 患者服务 → 智能导诊 → 云医助手 | 可以直接描述不适。匹配到已发布的健康知识时展示院内依据，未命中且启用模型时可单次同意发送问题。急症优先提示求助，个人报告与用药请找医生或药师。 |
| ROOT → 云医助手配置 → 知识文档 | 用「批量导入」粘贴文本或选取 TXT、Markdown 文件。预览后存草稿或审核发布。导入内容默认只参与本地检索，不训练模型。 |
| 药房 → 药库管理 | 创建采购单后直接由获授权的药房人员验收或作废。验收前不增加库存。处方审方、调配、复核和发药流程保持不变。 |

## 4.0 门诊联动

| 工作区 | 主要变化 | 核验方法 |
| --- | --- | --- |
| 手机服务 | 常看医生、就诊引导、检查时段、处方进度、随访和健康时间轴 | 切换本人和家人，再查看同一项目的两份已发布报告。核对姓名、就诊卡、单位和报告时间。 |
| 护理与诊室 | 分诊、到诊交接、结构化病历、补记审核及原号回诊 | 记录接诊前观察，核对医生收到的内容。医技结束后复用同一就诊号，核对无第二笔挂号费。 |
| 医技 | 设备排期、报告提醒和签收、检验指标 | 两次选择不同日期，确认改约释放原时段。未发布的报告不出现在患者端。 |
| 药房 | 处方四项用法、驳回关联重开、分步发药、采购与调价 | 原方驳回后核对退款和预留量。新方依次审方、调配、复核、发药。查看原方追溯。 |
| 管理中心 | 岗位授权收窄、会话、变更记录、知识修订、就诊反馈和运营趋势 | 以管理员与普通工号分窗验证。收回权限后，即使旧窗口仍开着，服务端也校验本次请求。 |

### 三个可复现的场景

**在手机上查报告。** 首页点「查报告」，按就诊日期查看「已发布」「等待结果」「需先办理」。点具体项目可查看对应结果和下载 PDF。检查报告需完成复核，处置记录需确认完成。当前就诊的必要项目完成、尚未开处方时，页面才提示回原诊室。断网或重新同步期间，请以现场信息为准。

**从付款走到诊室。** 患者手机付款后先拿到凭证。到院报到才入队，过号后保留原号并排到本诊室队尾。用两位患者、对应医生和 R001 按[演示指南第 6 节](演示指南.md#arrival)操作，核对报到前后只有一笔挂号费。断网后先看现场大屏，重新同步成功才显示最新叫号。

**再演示部分退款。** 患者进入「就诊详情 → 费用明细」，可见本次实付、已支付和已退款。展开「门诊合并支付」即可查看每项的退款去向。挂号 25 元，三项医技共 187 元，只退未执行的换药费 35 元，患者实付应从 212 元变为 177 元。可按[演示指南第 5 节](演示指南.md)操作。

账单只统计当前就诊的成功流水。合并付款按笔计数，退款按原交易、项目和渠道核对。未识别原单或退款超过原单时，保留账面金额并提示窗口核对。下载与打印保留逐笔凭证。药品计价使用整数分 `priceFen`，`price` 继续按元返回供旧版读取。负数显示为 `-¥18.00`。

| 从哪里开始 | 操作与核对 |
| --- | --- |
| 患者端 | 访客查号、按科室导诊、绑定家人、大字与夜间模式。用两位患者验证候补递补，再以同科医生改约演示价差。持动态码到窗口核验。就医清单按当前卡和就诊号列出缴费、检查进度、回诊和取药任务。可查凭证、报告和费用 PDF。 |
| 医护端 | 诊室断点续写、个人处方组合、分步检查复核、标本条码、处置签到、药房采购收货及按批次盘点。窗口支持多范围现金核对、归档和复查。 |
| 管理端 | 停诊、恢复、指定同科替代医生，查看受影响人数和运营报表。工号、补卡和审计另由系统管理员办理。 |
| 公共屏和导览 | 大屏默认静音，可主动启用设备本地中文语音。导览可切楼、选无障碍路线，无 WebGL 时显示二维平面图。 |

## 数据与权限

- 患者身份绑定当前就诊卡和实际登录人。家人授权、撤销及切卡由后端校验。医护就诊范围按工号绑定的医生 ID 或项目种类过滤。运营账号读取汇总和配置，系统管理员拥有跨岗业务权限。
- 浏览器登录使用入口标识 `X-Portal`、当前标签页的 `X-Session` 选择器和匹配的 HttpOnly Cookie。仅选择器不能登录。未声明门户的本机 API 客户端使用独立的随机会话令牌。登录有效期 90 分钟。MySQL 只保存会话令牌的摘要，服务重启后仍按原到期时间和当前授权校验。H2 内存演示重启后需重新登录。
- 身份、角色和数据归属由服务端验证，页面菜单只负责呈现。管理操作集中在 `/api/admin`，其他业务共用受控的 `/api` 资源。旧的 `/api/demo/{role}` 已禁用。
- 公开大屏采用字段白名单。队列变更后由 SSE 提醒客户端重新读取自己的视图，断线有轮询和重试。管理统计按就诊日计人次，按收退发生日计净收。
- 模拟支付使用整数分。普通挂号建单不占号。候补只为获通知的就诊人短时保留号源，成功回执在事务内复核价格、可用号源或库存。就诊卡、项目和订单均受归属检查。挂号成功才产生预约，同一次门诊可合并 1–20 项，按项目保留收退款流水。
- 业务数据在 MySQL 模式下持久化。待付链接、家人邀请码及暂未领取的临时取卡码只存于当前进程，重启会取消未付款的订单。当前为单实例课设。

患者端首页和单笔缴费凭证使用最新的执行地点。调整诊室或项目地点时，相关未完成就诊会收到站内消息。三维导览仅覆盖演示楼的四层，未收录的地址展示文字指引。

## 接口速查

<details>
<summary>展开主要业务接口和用途</summary>


本机样例可打开 [OpenAPI 接口定义](http://127.0.0.1:8096/api/openapi)，获取带入口、会话参数和响应说明的 JSON。MySQL 运行模式默认关闭此文档。

普通 JSON 响应有 `list`、`totalCount`、`msg` 和 `status`，list 可为列表或对象。SSE 连接使用事件流。匿名访问受限资源返回 401，已登录但无权访问通常返回 403，状态冲突返回 409。

| 请求 | 作用 |
| --- | --- |
| `GET /api/hello`、`GET /api/screen` | 模式与日期、公开候诊信息 |
| `POST /api/login`、`POST /api/logout` | 岗位账号或就诊卡登录、退出 |
| `GET /api/appointments/week` | 公开七日时段和剩余名额。传入 `move` 时校验预约归属和原预约状态 |
| `POST /api/appointments/{id}/check-in`、`PUT /api/appointments/{id}/reschedule` | 报到或改约，需要预约修订号 revision |
| `GET /api/screen/events` | SSE 只发送队列刷新信号 |
| `POST /api/account/register`、`POST /api/account/recover`、`POST /api/account/password` | 建卡、恢复、改密 |
| `GET /api/account/family`、`POST /api/account/invite`、`POST /api/account/link` | 查询就诊人、生成一次性授权码、接受授权 |
| `POST /api/account/reissue` | 仅限 ROOT 核验就诊卡、姓名、补发原因和本人确认，原卡号保持不变 |
| `GET /api/templates`、`GET /api/admin/template-drugs`、`PUT /api/admin/templates` | 医生查询启用模板。运营和系统管理员可维护模板和查阅药品目录 |
| `POST /api/account/switch`、`DELETE /api/account/family/{card}` | 切换当前卡、解除关系 |
| `GET /api/admin/directory`、`PUT /api/admin/{类型}` | 管理汇总和目录维护。staff 仅限系统管理员。其他类型包括 department、doctor、service、article、settings |
| `PUT /api/admin/archive` | M001 或 ROOT 停用与恢复科室、医生、收费项目。传入 kind、id、archived、revision。没有状态记录时 revision 为 0，保留原编号、财务和就诊历史 |
| `POST /api/messages/read` | 仅更新当前登录身份的消息已读位置 |
| `GET /api/board?day=YYYY-MM-DD`、`GET /api/doctors?day=YYYY-MM-DD` | 岗位可见数据、号源 |
| `GET /api/doctors/week`、`PUT /api/schedule` | 查询七日出诊表、调整全天或半天限额。morningQuota 为空表示全天共享，previousRevision 用于防止旧页面覆盖新排班 |
| `POST /api/payments` | 创建支付单。传入 `requestKey`、`channel` 以及 `registration` 或同次就诊的 `registerId` 与 `orderId` 或 `orderIds` |
| `GET /api/payments/{no}`、`POST /api/payments/{no}/simulate` | 原会话查询，模拟结果取 `SUCCESS` 或 `FAILED` |
| `POST /api/payments/{no}/cancel`、`POST /api/payments/{no}/ticket` | 取消待付单、领取成功挂号的凭证 |
| `POST /api/simulator/inspect`、`POST /api/simulator/submit` | 独立模拟页查询和确认，不需要工作人员登录，必须持有短时凭证 |
| `GET /api/payments?day=YYYY-MM-DD&page=1` | 按创建日分页查单，支持 `term`、`channel` 和 `state` 组合过滤，`REFUND` 表示退款 |
| `GET /api/visits/{id}/tracking` | 管理员专用，返回流程节点、分岗状态和本单收支摘要 |
| `GET /api/visits/{id}`、`GET /api/visits/{id}/history` | 本次详情、既往记录 |
| `POST /api/visits/{id}/transition`、`PUT /api/visits/{id}/note` | 叫号、接诊、退号、结诊及病历保存 |
| `POST /api/visits/{id}/diagnosis` | 按病历修订号确认诊断 |
| `POST /api/visits/{id}/orders`、`POST /api/visits/{id}/orders/{line}` | 开单、作废、结构化检验结果、审方驳回、发药、退药和退费 |
| `GET /api/receipts?day=YYYY-MM-DD` | 按收退款发生日查成功流水，供对账和日结 |
| `POST /api/drugs`、`PUT /api/stock/{id}/threshold` | 药品建档和预警值调整 |
| `GET /api/stock/{id}/batches` | 查看批次存量与有效期，发药优先扣减即将到期的有效批次 |
| `POST /api/stock/{id}`、`GET /api/movements` | 入库可指定批号 batchCode 和有效期 expirationDate，查询最近 150 笔库存变动和批次明细 |
| `POST /api/help` | 查询排班、院内位置或操作手册 |
| `PUT /api/appointments/closure` | 按医生及出诊日停诊或恢复。接诊后的病历不受影响 |
| `GET/POST /api/appointments/waitlist`、`DELETE /api/appointments/waitlist/{id}` | 查询当前就诊人的候补、按时段申请或退出 |
| `GET/PUT/DELETE /api/visits/{id}/draft` | 接诊工号自己的病历草稿，正式保存须同时核对稿件版次 |
| `GET/POST /api/visits/{id}/orders/{line}/workflow` | 权限与阶段检查，检查复核、检验和处置 |
| `GET /api/payments` | 默认按建单日，传 timeBasis=SETTLED 切至收退款发生日，可查合并单号 |
| `GET/POST /api/receipts/reconciliations` | 按日期和范围查历史、保存交班。ALL 全院，MINE 实际经办，ORIGIN 按原收款人 |

</details>

## 服务助手及边界

默认用公开排班和本地操作手册答复。在线查号与挂号页面使用相同的时段计算。导诊只提示服务地点和科室目录，所有挂号、诊疗与收款动作仍由用户在对应页面确认。系统按标题、关键词和正文分段检索，显示命中来源、段落及服务文档版本。首次安装含 61 篇可维护的本地文档。患者可按六个阶段选择 41 个常见问题。询问「我现在该去哪」时，手机根据当前就诊卡和所选就诊记录显示下一步，切换就诊记录会清空当前对话。没有配置密钥时保留全部本地查询。

ROOT 可在「管理中心 → 云医助手配置」管理文档、模型和检索条数。运营工号只能维护原有本地导诊内容。办事问题仅在用户选择整理且首条依据获准时，向 DeepSeek 提交获准片段。健康问答须由患者逐条确认才会发送该条问题，不附带账户、就诊记录或其他聊天内容。请仅输入教学用的虚构情况，不要输入真实个人资料。

全程请使用虚构身份。未连接真实医保、实名验证、短信、支付渠道、医疗设备或临床系统。所有金额、药品和结果仅为教学示例。

## 第三组职责

| 成员 | 负责方向 | 具体工作 | 交付物 |
| --- | --- | --- | --- |
| 何宇轩（组长） | 总体框架与业务逻辑 | 统筹三端架构、业务状态与权限规则，设计挂号、接诊、结诊的前置条件，负责管理端和知识发布权限。 | 系统架构图、状态转换表、权限矩阵及管理端配置 |
| 吴江 | 患者移动端与就医指引 | 负责手机查号、建卡与家人代办、报到、候诊提醒、报告中心、院内导览和云医助手的患者端交互。 | 移动端页面、就医清单、六阶段问答入口及适配用例 |
| 何睿 | 服务器部署与运维 | 负责服务器环境、SSH 密钥登录、MySQL 建库与迁移、应用托管、HTTPS 证书续期、备份和回退。 | 部署手册、迁移清单、服务检查与恢复步骤 |
| 贾钧翔 | 挂号收费与对账 | 负责分时号源、付款占号、候补递补、改退号、合并缴费、原单退款以及窗口日结和运营统计。 | 挂号与收银模块、收退款流水、交班对账表 |
| 张艺楷 | 医生诊室与医技 | 负责医生叫号、病历、检查检验及处置申请、采样和报告复核、回诊开方、结诊与脱敏候诊屏。 | 诊室工作台、医技执行单、报告和处方流程 |
| 邸鑫业 | 药房库存与回归测试 | 负责审方、发退药、批次效期、采购盘点，组织多账号回归，核对处方、库存与退款记录。 | 药房与药库模块、库存台账、多账号测试报告 |

## 医护工作台与患者病情

在患者“我的就诊”里选择“填写病情”。病情补充为选填，报到不依赖填写情况。本人可以单独决定是否在当前就诊期间分享其他医生已结诊的摘要。代办人无权代授，改约后须重新核对。

医生工作站左侧显示就诊队列，中间编辑病历和医嘱，右侧核对患者自述、既往记录和就诊动态。选择患者时先核对姓名、候诊号和就诊号。不同患者标签分别保存内容。需要在另一模块核对时可切换工作标签。关闭前先检查未提交标记和草稿同步状态。

- 使用 Ctrl 或 ⌘ 加 K 查找可见患者或模块，加 / 定位菜单。拖动分栏或用方向键调节宽度，双击复位。
- 工作标签可固定、关闭其他和恢复最近关闭。工作台设置提供舒适和紧凑密度。表格中的勾选只用于汇总、筛选或库存名单导出。
- 按权限进入管理中心后维护排班、科室、项目和账号。高风险操作按原有规则二次确认。
- 当前源码为 4.1.0，原 4.0.0 下载包仅供历史版本复现。升级前备份并阅读[迁移步骤](deploy/README.md)，已有账号库在升级后单独开通护士工号。

## 界面参考与来源

医生工作区参考 [OpenMRS](https://openmrs.org/product/) 的患者信息层次、[Bahmni](https://www.bahmni.org/screenshots) 的分屏交互和 [Epic 培训材料](https://siumed.edu/sites/default/files/2021-08/EPIC%20Info-Inpatient%20Student%20Training%20Exercise%20Booklet.pdf) 的患者身份展示。日历、筛选与错误定位分别参考 [OpenEMR](https://www.open-emr.org/wiki/index.php/OpenEMR_7_Calendar)、[Odoo](https://www.odoo.com/documentation/19.0/zh_CN/applications/essentials/search.html) 和 [NHS](https://service-manual.nhs.uk/design-system/components/error-summary)。移动流程参考 [MyChart](https://www.mychart.org/l/en-us/features/schedule/)、[Mayo Clinic](https://www.mayoclinic.org/apps/mayo-clinic) 和 [NHS App](https://digital.nhs.uk/services/nhs-app/toolkit/step-by-step-guide)。

ROOT 登录后的管理工作区使用纯色背景。服务大厅、患者登录、医护登录、管理登录及运营管理工作区采用[成都中医药大学附属医院（四川省中医院）官网院景实拍](https://www.sctcm120.cn/images/tupian3.jpg)，仅作为教学项目背景。图像权利归原权利人。项目使用东软云医疗标识，演示地点、医生与就诊数据均为虚构，与照片中机构的医疗服务无关。对外再发布时须确认素材使用权限。
