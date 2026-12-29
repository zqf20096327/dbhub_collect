<div align="center">
  <img src="imgs/logo.png" alt="StarBridge logo" width="140" />
  <h1>StarBridge · 星桥</h1>
  <p><b>星点成桥，互相点亮认真做的项目。</b></p>
  <p>开发者互相发现开源项目、你帮我点 Star、我帮你点回去的开源互助社区。</p>
  <p>
    <img src="https://img.shields.io/badge/license-GPL--3.0-orange?style=flat-square" alt="license" />
    <img src="https://img.shields.io/badge/Vue-3.5-42b883?style=flat-square" alt="vue" />
    <img src="https://img.shields.io/badge/Vite-8-646cff?style=flat-square" alt="vite" />
    <img src="https://img.shields.io/badge/Koa-3-33333d?style=flat-square" alt="koa" />
    <img src="https://img.shields.io/badge/PostgreSQL-17-336791?style=flat-square" alt="postgres" />
  </p>
  <p>
    <a href="https://starbridge.badhope.top"><b>来星桥看看 →</b></a>
    &nbsp;·&nbsp;
    <a href="https://github.com/badhope/starbridge/releases/latest"><b>下载 App（Android / Windows）</b></a>
    &nbsp;·&nbsp;
    <a href="https://github.com/badhope/starbridge/issues/59">项目自荐帖</a>
  </p>
</div>

![StarBridge 桌面端界面](imgs/preview.png)

<p align="center">
  <img src="imgs/preview-mobile.png" alt="StarBridge 移动端界面" width="260" />
</p>

> 想把星桥挂回你的仓库？点一下徽章就能来到这个项目的公开页：
>
> <a href="https://starbridge.badhope.top/p/badhope/starbridge"><img src="https://starbridge.badhope.top/badge/7.svg" alt="StarBridge 星桥 · 本站帮点" height="32" /></a>
>
> 在项目分享弹窗里也能一键复制 README 徽章的 Markdown。

## 这是什么

StarBridge（星桥）是一个基于 **EachStar** 改造而来的开源项目互助社区：

- 发布自己的公开仓库卡片，**完全免费**，不需要星币、押金或悬赏；
- 在发现页点击「帮点 Star」，后端用登录用户的 GitHub 授权替他点亮 Star，并记录这次互助（Gitee 登录代码保留，配置应用凭据后可开启）；
- 谁帮过你，就会出现在「回 Star 提醒」里；你点「一键回 Star」帮回去，对方也会收到你的帮助会给他的提醒；
- 发现页按作者把同一个人的仓库收进同一组，并在组头显示作者、仓库数量与「你已帮点 X / Y」，同组卡片只显示仓库名，谁帮过谁一目了然；
- 按 **1:1 对等** 计算：别人帮过我几次，我就回 Star 几次；没有货币、没有悬赏价格，只有「你帮我点，我帮你点回去」；
- 每个仓库卡片和整站都带分享入口：支持手机系统分享与一键复制链接，好友打开分享链接会看到专门的落地卡片，登录后即可直接帮点 Star，登录回跳也不会丢失该仓库；
- 默认支持 GitHub 一键登录（Gitee 配置后可开启），适配桌面端、移动端、PWA、Android 与 Windows 外壳，以及统一的「子夜星图」品牌视觉：深靛夜空、暖纸星笺与琥珀星光。

> 本项目以 [FTLIKON/EachStar](https://github.com/FTLIKON/EachStar) 为蓝本重构并更名，遵循 **GPL-3.0** 许可证。原项目最后更新停在 2022 年，这次把依赖、构建、安全、数据一致性都修到了 2026 年能直接部署的状态。

## 来星桥，把你认真做的项目递到广场

不用等做“大”了才拿来。一个还在长的小工具、一个认真维护的仓库，都值得被看见。

1. 打开 [starbridge.badhope.top](https://starbridge.badhope.top)，用 GitHub 一键登录；
2. 把公开仓库放上来，自动带出简介、语言和 Star / Fork 数；
3. 逛逛广场，帮喜欢的项目点一颗 Star 或 Fork；别人帮过你，回 Star 提醒会按 1:1 记着。

不想先发布，也可以去置顶的 [项目自荐帖](https://github.com/badhope/starbridge/issues/59) 留一条评论：仓库地址、一句话介绍、你希望得到的反馈。欢迎自荐，也欢迎转给正在认真做项目的朋友。

## 相比原版 EachStar 做了什么

### 1. 修掉「装不上 / 起不来」的硬伤

| 原问题 | 处理 |
| --- | --- |
| 前端 `main.js` 写 `./app.vue`，仓库里是 `App.vue`（Linux 区分大小写） | 改为 `./App.vue` |
| Vite 配置读取不存在的 `ssl/each-star.com.key/.pem`，配置加载即崩 | 删除硬编码 SSL，开发用 HTTP，生产由 Caddy 自动签发 HTTPS |
| 后端引用已被删除的 `routers/dev`，启动即崩 | 移除该引用（原 `/api/card/testadd` 等后门测试接口不再存在） |
| 后端硬编码 `https.createServer` 读 `./ssl` 私钥 | 改回标准 HTTP 监听，HTTPS 交给反向代理 |
| 前端 `logo.vue` / `navi.vue` 引入未声明的 `@vueuse/core` | 去掉未使用的 `useDark` |
| 未使用的 `vue-cookies`、`qs` 等依赖 | 清理 |

### 2. 安全修复（重点）

- **登录态伪造漏洞**：原版把 `githubId / githubName / githubAvatar / githubToken` 直接存明文 Cookie，且中间件直接把 `githubId` 当登录身份——任何人改一下 Cookie 就能冒充别人。现在改为 **签名 + HttpOnly 的 `sb_session` / `sb_token` Cookie**，服务端只认签名会话；会话 JSON 做 URL 编码；前端展示用的 `githubId` 等明文 Cookie **不再参与鉴权**。
- **OAuth CSRF**：登录加随机 `state`，签名后存 10 分钟有效的 HttpOnly Cookie，回调校验并立即作废，防重放。
- **已泄露的私钥**：原仓库提交过 `EachStar-backend/src/ssl/each-star.com.key/.pem`。本仓库已删除并 `.gitignore` 掉 `*.key / *.pem / ssl/`；生产证书由 Caddy 自动申请。**如果你曾复用这对证书，请立即作废重签**（这是上游域名的证书，正常与你无关）。
- **越权操作**：修改 / 删除卡片原先不校验归属，任何人可改他人的卡片；现在会校验 `user_id` 与登录用户一致，否则 403。
- **CORS 白名单**：原硬编码 `https://each-star.com` 且漏了 PUT；现在只对 `CORS_ORIGIN` 里配置的来源回 CORS 头，同域反代时默认不启用 CORS。
- **GitHub OAuth scope 收窄**：从 `repo` 改为 `public_repo`（只操作公开仓库，不需要读写私有仓库的权限）；内部接口不再返回 `userId`，不泄漏用户 GitHub ID。
- **输入校验**：仓库链接必须严格匹配 `https://github.com/owner/repo` / `https://gitee.com/owner/repo`，防止把任意 URL 拼进 GitHub API；`cardId`、分页偏移、描述长度全部校验；错误日志不再打印 OAuth 授权码。
- **统一错误处理**：业务错误返回 `{ code, message }`，未知错误不向客户端泄漏堆栈。

### 3. 数据一致性

- **连接池泄漏**：原版每个请求 `new RepositoryPostgres()` 且从不释放，构造函数还各自新建 Pool。现在全进程单例共享一个连接池，进程退出时优雅关闭。
- **卡片与帮点事务化**：发布、编辑、删除、帮点 Star 全部放进事务；帮点时对卡片行 `SELECT ... FOR UPDATE`，先检查是否重复，再写 `user_star`，并返回最新 `starCount`。
- **重复帮点约束**：`user_star` 增加 `UNIQUE (type, user_id, card_id)`；同一用户对同一仓库只能记录一次帮点，但同一仓库可以被任意多人帮点，不设次数上限。
- **主键与 ID**：去掉有符号 32 位截断风险的 `genId`，`cards` / `user_star` 改用 `BIGSERIAL`；`users` 主键改为 `(type, id)`，避免 GitHub 与 Gitee 数字 ID 撞车。
- **历史互助保留**：删除自己的仓库卡片只影响展示，不删除别人帮过你的 `user_star` 记录；`return-favorites` 仍能基于历史记录提示回 Star。
- **修复「我的仓库」统计漏 type**：`getCardsByUserId` 的 count 查询补上 `type` 条件。

### 4. 功能与体验修复

- 移动端切换账号类型（`updateUser` 判断写错）后不刷新列表 → 修正并同步传入 `type`。
- 移动端删除卡片失败分支调用未导入的 `errorMessage()` → 补上导入。
- 移除一键 Star 后不必要的 1 秒延迟。
- 卡片列表 `:key` 用对象改为 `id`。
- `v-loading.body` 旧写法改为 Element Plus 的 `v-loading`。
- 修复列表 `el-popover` 绑定未定义 `visible`、路由守卫 `next()` 漏调等问题。
- 请求用户信息失败不再抛未捕获异常。
- 分页接口的 `count` 改为真正的数字（原来依赖 BigInt 序列化成字符串）。

### 5. 依赖升级

| 前端 | 原版本 | 现版本 |
| --- | --- | --- |
| Vue | 3.2.38 | 3.5.48 |
| Vue Router | 4.1.5 | 4.6.5 |
| Element Plus | 2.2.18 | 2.14.10 |
| Vite | 3.0.9 | 8.4.5 |
| @vitejs/plugin-vue | 3.0.3 | 6.1.2 |
| axios | 1.1.3 | 1.23.0 |
| sass | 1.55.0 | 1.109.0 |

| 后端 | 原版本 | 现版本 |
| --- | --- | --- |
| Koa | 2.13.4 | 3.3.1 |
| 路由 | koa-router 12 | @koa/router 16 |
| CORS | koa2-cors 2.0.6 | @koa/cors 5.0.0 |
| koa-body | 5.0.0 | 8.0.1 |
| axios | 0.27.2 | 1.23.0 |
| dotenv | 16.0.3 | 18.0.10 |
| pg | 8.7.3 | 8.23.1 |
| TypeScript | 4.6.3 | 5.9.3 |
| 运行/编译 | ts-node + nodemon | tsx 4.23（开发）+ tsc 产物（生产） |

同时移除了 20 多个未使用的后端依赖（`googleapis`、`nodemailer`、`jsonwebtoken`、`bcryptjs`、`validator`、`ajv`、`koa-bodyparser`、`koa-sslify` 等）。

### 6. 品牌重塑

- 全新名字 **StarBridge · 星桥**（星点连成桥，让好项目与愿意点 Star 的人相遇），当前品牌口号「星点成桥，互相点亮认真做的项目」。
- 自绘矢量品牌标：深蓝圆角夜空 + 蓝星光晕 + 金色拱桥与四角星节点，内联 SVG 组件 `BrandMark` 贯穿页头、登录弹窗、页脚与移动抽屉；favicon 同步为 SVG + 多尺寸 ICO。
- 全站 UI、标题、包名、目录名去掉 EachStar 痕迹；删除了原站长的 ICP 备案号、QQ 群、QQ 二维码、个人邮箱等不属于本项目的对外信息。
- 「本站已开源」链接由 `VITE_REPO_URL` 配置：官方构建未设置时默认指向 `https://github.com/badhope/starbridge`，自托管显式留空可隐藏入口。
- 原仓库的 `LICENSE`（GPL-3.0）保留，README 与页脚保留对 EachStar 的署名。

### 7. 界面与交互重做（v2 UI）

- **统一浅色设计系统**：`frontend/src/assets/styles/app.scss` 定义全局设计 token（浅灰背景、白色表面、蓝色主操作、星光金点缀、统一圆角与轻阴影），并集中重写 Element Plus 的输入框、弹窗、消息、分页、下拉菜单、抽屉样式；移除旧深色主题，不加载外网字体。
- **可复用视觉组件**：新增 `components/BrandMark.vue`（品牌标）与 `components/AppIcon.vue`（统一封装 `lucide-vue-next` 图标库），替代旧 logo 与零散图标写法。
- **桌面端**：居中导航 + 平台分段切换 + 账户菜单的三段式粘性顶栏；`1160px` 内容栅格（仓库列表 + `312px` 粘性侧栏）；仓库列表改为整块白色圆角容器，带骨架屏、空状态、已获帮点标签与分页；侧栏收敛为「免费发布 / 互助玩法」与「更新公告 / 本站已开源」卡片；发布、编辑、登录弹窗改为居中 `520px` 卡片，用互助说明条替代旧悬赏表单。
- **移动端**：`60px` 粘性顶栏、独立圆角仓库卡片与全宽「帮点 Star」按钮、右侧账户抽屉（互助提示 + 导航 + 退出登录）、「我的仓库」顶部全宽「+ 发布仓库」按钮与抽屉发布入口；发布与编辑使用全屏表单，和桌面端共用同一套表单与互助说明。
- **细节修复**：补齐事件总线 `bus.off` 清理，避免组件重复挂载后重复刷新；发布成功后重置表单；平台切换增加冷却时间与加载态；所有按钮补齐可读文案与状态（登录 / 已帮点 / 保存中 / 冷却中）。

### 8. 品牌视觉打磨（星点成桥，历史阶段）

- **品牌标识**：新增 `components/BrandMark.vue` 内联矢量标与 `assets/images/starbridge-mark.svg` 静态矢量文件——深蓝圆角夜空、蓝星光晕、金色拱桥与四角星节点；`BrandLogo.vue` 改用矢量标并重排字标，`imgs/logo.png` 与 favicon 全部替换。
- **品牌色板**：确立「星夜蓝 `#0b1634` × 星光蓝 `#2b55e6` × 星光金 `#f2b84b`」体系，保留浅灰白阅读基底；蓝色承担主操作，金色承担星点、发布与回 Star 标识。重写 `app.scss` 设计 token，并同步 Element Plus 主色、输入框、弹窗、遮罩与文字选中样式。
- **桌面端**：顶栏与页脚顶部加入蓝→金细线；激活导航改为深蓝渐变胶囊 + 金色图标；页头加入星轨弧线纹样；侧栏发布卡重做为深蓝星空主视觉（金色星桥弧线、金色发布按钮、免费发布提示条）；页脚改为深蓝品牌页脚，展示品牌标、字标与口号；登录弹窗头部与弹窗顶部细线呼应。
- **移动端**：未登录登录卡改为深蓝星空主卡（矢量标、金色 GitHub 按钮、玻璃质感 Gitee 按钮、「星点成桥」徽章）；抽屉激活项改为深蓝 + 金色图标，并加入品牌签名、互助提示与发布入口；页脚改为深蓝品牌页脚；主内容区底部只保留 `34px` 安全留白（发布按钮已改为流内按钮，不再用悬浮按钮）。
- **品牌文案**：全站统一口号「星点成桥，让每一个开源项目都被看见」；侧栏主标题「把你正在做的项目，递给懂它的人。」；核心互助文案「你帮我点，我也帮你点」贯穿发布弹窗与回 Star 提醒。
- **验收**：桌面 1440×900 与移动 390×844 视觉截图无横向溢出、控制台 0 报错；桌面端与移动端全链路功能回归通过（发布 / 编辑 / 删除 / 帮点 Star / 回 Star 提醒 / 平台切换 / 登录弹窗 / 抽屉与登出）。

### 9. 纯互 Star 机制

- **移除货币与悬赏**：数据库删除 `users.price` 与 `cards.star_price / star_num / expire_time`，后端移除启动币、扣币、退款、过期过滤逻辑，前端移除星币组件、悬赏步进器、余额校验与所有「星币/云币/悬赏」文案。
- **免费发布**：发布仓库只需要 GitHub / Gitee 仓库地址与选填简介，发布后立即展示在发现页；发现页返回全部卡片，并按帮点时间刷新排序。
- **帮点 Star**：点击「帮点 Star」后调用 GitHub / Gitee API 点亮 Star，写入 `user_star`，并返回最新 `starCount`；同一用户对同一仓库只记一次，卡片显示「已获帮点 N」。
- **回 Star 提醒**：谁帮过你，就会出现在侧栏 / 移动端「回 Star 提醒」里，显示对方待回 Star 的仓库；累计计数按 1:1 对等，对方帮过 N 次就提示回 N 次，回够后标记已回、不再提醒。别人新帮你点 Star 后，登录页面每 20 秒检查一次（切回页面也会立即刷新），弹出站内「回赞提醒」并带「去回 Star」按钮；服务端记录已读时间，离线期间收到的新帮点会在下次打开时补提醒，同一批提醒不会重复弹。
- **只提醒不自动操作**：回 Star 提醒只负责展示，**不会后台自动 Star**；只有用户本人点击「一键回 Star」才会调用 `/api/card/star`，用其 OAuth 授权去 Star 对方。
- **使用公约与 Star 风控护栏**：新增站内「使用公约与免责声明」弹窗（页脚「社区公约」、帮助弹窗、登录提示均可打开，正文见 [`docs/COMMUNITY_POLICY.md`](docs/COMMUNITY_POLICY.md)），明确反对刷量/买卖 Star、说明第三方平台免责，并倡议点完 Star 后去对方仓库提 issue 或小 PR。后端对站内 Star 增加默认护栏：每账号每个自然日（北京时间 0 点重置）最多 15 个、每分钟最多 5 次、两次至少间隔 3 秒（`STAR_DAILY_LIMIT` / `STAR_PER_MINUTE_LIMIT` / `STAR_MIN_INTERVAL_MS` 可调），超限返回 429 `STAR_DAILY_LIMIT` / `STAR_TOO_FAST` 与 `Retry-After`；回赞提醒卡显示今日已帮点 `used/limit`，每项仓库名可直达仓库，并提示「点完 Star 后顺手提个小 PR」。
- **子夜星图视觉升级（2026-12-26）**：把原先偏平、偏灰的暖纸底整体换成「深靛夜空 × 暖纸星笺 × 琥珀星光」——深色夜空底 + 呼吸星点、桌面首页巨型星图轨道与桥形连线、深色玻璃导航/搜索/新手引导、琥珀金主按钮与激活态、暖纸项目卡多色项目徽记与悬浮阴影、星夜发布卡与深空余晖页脚；手机端同步暗色导航、星点光晕页头、暖纸卡片与金色 CTA；登录弹窗、帮助、公约、搜索、分享落地与 360/390px 小屏全部适配，`prefers-reduced-motion` 下关闭星点/轨道/漂浮动画，关键文字对比度均达 AA 以上。第二轮细节优化补充：星空底层缓慢漂移；桌面与手机导航底部出现青金滚动进度线（支持 `animation-timeline: scroll()` 的浏览器）；手机页头加入星轨与十字星 SVG；项目卡纸面顶部增加细高光；侧栏「更新公告」补入最近 3 条动态并默认只展示最新 4 条，可展开全部 14 条，避免侧栏过长。
- **无货币化验收**：全仓搜索前端、后端与新建数据库脚本，已无星币、云币、悬赏、`starPrice/starNum/expireTime` 业务耦合。旧版按时间排序的 `GET /api/card`、`/api/user/@me` 等无消费者接口已删除，Star 接口统一为 `POST /api/card/star`，不再保留旧路径兼容层。

### 10. 仓库元数据自动获取与 Fork

- **自动读取仓库信息**：发布或编辑仓库时强制刷新一次；浏览项目广场、我的仓库、分享落地页时，后端按需读取 GitHub / Gitee 的公开仓库接口，补全仓库描述、主语言、平台 Star / Fork、最近推送时间和归档状态。成功结果缓存 12 小时，失败后 10 分钟重试；保留旧快照，不阻塞列表加载。
- **卡片信息更完整**：每张卡片展示作者推荐语（`context`）、仓库官方简介（与推荐语不重复时显示「仓库简介」）、主语言、平台 Star / Fork、本站帮点 / 本站 Fork 和最近更新时间。
- **操作按钮一目了然**：别人的项目提供「帮点 Star」「Fork 仓库」「查看仓库」「分享」四个按钮；自己的项目同样展示这四个按钮，其中「帮点 Star」「Fork 仓库」置灰并可通过「分享给朋友」发给朋友来帮点；「我的仓库」提供编辑、删除、查看仓库、分享。移动端操作区采用两列网格，避免四个按钮挤在一行，360px 窄屏无横向溢出。
- **Fork 能力**：新增 `POST /api/card/fork`，后端用登录用户的 OAuth token 调用 GitHub / Gitee 的 Fork API，成功后写入 `user_fork`（唯一约束 `type + user_id + card_id`），返回最新 `forkCount` / `forked`。不能 Fork 自己的项目，重复 Fork 返回 409；当前 Fork 只做站内记录与计数，不接入 1:1 回 Star 提醒。分享落地卡片同步支持 Fork，并在简介中优先展示仓库官方描述。
- **状态实时同步**：分享落地页与项目广场共用 `cardStarChanged` / `cardForkChanged` 事件，用户在分享页帮点 Star 或 Fork 后，关闭分享页回到广场时对应卡片立即变为「已帮点」「已 Fork」，不再出现状态滞后。若遇到跨标签页等场景导致的重复操作，前端会识别 `ALREADY_STARRED` / `ALREADY_FORKED`（HTTP 409），自动补拉详情同步计数并显示蓝色提示，不再弹出红色报错。
- **帮助与引导**：桌面端顶部新增「帮助」入口、移动端顶部新增问号按钮，账户菜单内也有「帮助与引导」；首次访问会在页面顶部看到四步新手引导条（可收起并记住状态，随时可从「帮助」重新打开）。帮助弹窗包含四步玩法、三条核心规则（1:1 回 Star、不能自帮点、免费发布）与常见问题（登录、项目详情、Star 与 Fork 区别、回赞规则、分享链接、README 徽章、互助记录、搜索、收费等），桌面与 360 / 390px 手机端均验证无横向溢出。
- **项目广场搜索与排序**：`GET /api/card/grouped` 新增 `q` 与 `sort` 参数。搜索匹配仓库名、作者推荐语、作者名、仓库官方简介、主语言和 topics，结果仍按作者分组且同一作者不跨页拆散；排序支持 `active`（最近活跃，默认）、`newest`（最新发布）、`stars`（本站帮点最多）、`forks`（本站 Fork 最多）；卡片/详情里的语言与主题标签可点击直接按它搜索。桌面与手机端在项目广场顶部展示搜索框和排序切换，搜索无结果时显示明确空状态并可一键清空搜索。
- **我的仓库总览与互助记录**：`GET /api/card/@me` 增加 `summary`（已发布仓库、收到帮点、收到 Fork、平台 Star/Fork、我帮过的 Star/Fork）；新增 `GET /api/card/activity` 返回当前用户帮点过和 Fork 过的项目。桌面与手机端「我的仓库」顶部展示四项总览，点「我帮过的项目 → 查看记录」可在我帮过的 Star / Fork 之间切换查看；总览只统计当前仍存在的仓库与真实完成的站内操作，Fork 也会刷新卡片活跃时间。
- **站内项目详情**：点卡片上的项目标题打开站内详情弹窗（`GET /api/card/detail` 扩展返回 `starHelpers`、`forkHelpers`、`ownerCards`、`ownerCardCount`），展示完整推荐语与仓库简介、主语言、平台 / 本站 Star 与 Fork、主题标签、项目主页、归档状态、最近帮点 / Fork 的伙伴（仅公开昵称、头像、操作时间，最多各 8 位，不暴露 userId），以及同作者的其他项目。同作者项目可在弹窗内直接切换；访客显示登录按钮，登录用户可直接帮点 Star / Fork / 查看仓库 / 分享，自己的项目保留置灰按钮与分享引导。卡片标题改为打开站内详情，「查看仓库」仍直达 GitHub / Gitee。
- **移动端首屏优化**：手机端把项目列表放在首位，大登录卡片移到列表之后，并在列表上方保留轻量登录引导条；新手引导在手机端默认折叠为一条可展开的指引，尚未收到回赞时不显示空提醒卡片。手机 390px / 360px 访问时第一个项目卡片在首屏内可见。
- **数据库增量结构**：后端启动时执行幂等 `ensureSchema()`，自动为 `cards` 增加 `repo_meta` / `repo_meta_at` / `repo_meta_failed`，并创建 `user_fork` 表与索引；`backend/createTables.sql` 已同步，不需要手工停机迁移。
- **验证边界**：线上已验证 GitHub 元数据抓取、按作者分组、自有项目置灰态、访客态 Star / Fork 按钮与手机端 360 / 390px 布局；Fork 真实上游写入与登录态按钮交互通过接口实现与本地 mock 验证，未使用第二账号对真实第三方仓库做端到端 Fork。

### 11. 星图手记品牌与体验完善（0.0.1）

- **品牌重塑**：从高饱和蓝白渐变模板转向更克制的「星图手记 / 夜间天文台」气质——暖纸底 `#f3efe5`、墨蓝主色 `#1f3f6e`、黄铜星光 `#b9791e`，标题使用中文衬线，正文保持清晰无衬线，辅以等宽小标签、细线、星图点阵与桥形弧线；重绘 `BrandMark` 与 favicon，新增 1200×630 分享封面 `frontend/public/og-cover.png`，页头、导航、登录卡、页脚与弹窗文案同步改为更自然具体的人话。
- **分享预览**：项目分享链接改为 `/s/:id`（Gitee 带 `?type=Gitee`），服务端输出项目级 `<title>`、描述、Canonical、Open Graph / Twitter Card 与封面，并自动跳转到站内 `/#/?card=id`（兼容原有 hash 分享链接）；失效或非法链接显示带品牌样式的 404 预览页。站点 `index.html` 同步补齐站点级 OG / Twitter 元信息。
- **国内头像加速**：新增 `GET /api/avatar?src=`，只代理 `avatars.githubusercontent.com` 与 `portrait.gitee.com` 的 HTTPS 头像，不跟随重定向，限制类型与 1MB 大小，带 12 小时内存缓存与并发合并；前端统一走 `lib/avatar.js`，代理失败时无缝回退首字母头像。
- **作者在详情内管理项目**：自己的项目打开站内详情后可直接「编辑」「删除」，无需回到「我的仓库」；编辑保存后详情原地刷新，删除后弹窗关闭并同步刷新列表。
- **写接口限流**：按登录用户计数（未登录按 IP），Star 5 次/分钟且另有每日 15 个 / 间隔 3 秒的 Star 风控护栏、Fork 20 次/分钟、发布/编辑 20 次/10 分钟、删除 15 次/10 分钟，超限返回 429 `{ code: 'RATE_LIMITED' }` 与 `Retry-After`；头像代理 300 次/分钟、分享预览 180 次/分钟。
- **工程收尾**：版本统一为 `0.0.1`；新增 GitHub Actions CI（PostgreSQL 服务 + 前后端构建 + 后端 74 项冒烟断言）；北京源站 Nginx 为 `/s/` 增加反代并为 `index.html` 设置 `Cache-Control: no-cache, must-revalidate`；冒烟脚本补充分享预览、头像代理白名单与限流断言。

### 12. 星图手记主题打磨与体验收口（0.0.2）

- **暖纸墨蓝统一**：把弹窗、表单、骨架屏、分页、公告卡、账户菜单里残留的冷灰、冷白与亮黄按钮全部收回暖纸 × 墨蓝 × 黄铜体系；辅助文字 `--sb-faint` 加深到 `#777268`，正文基准调到 `15px / 1.6`，卡片简介、徽标、标签与弹窗字段整体放大一档，暖纸底上的小字更清楚。
- **手机吸顶与安全区**：桌面与手机顶部栏改为近实色渐变并保留轻模糊，滚动时不再透出背后的文字；手机端补齐 `viewport-fit=cover` 的顶部与左右安全区；页脚不再等列表加载完才出现，避免首屏闪动。
- **卡片与触控**：桌面、手机卡片都支持整卡点击进项目详情（忽略按钮与文字选中）；手机卡片按钮统一到 `44px` 高，次要操作（查看仓库、分享）与登录引导条放大到便于拇指点击的尺寸；新增 `prefers-reduced-motion` 降级，尊重系统减少动态效果设置。
- **新手引导与分享落地**：侧栏 kicker 改为「星图手记 · 递出项目」并加黄铜细线与衬线标题；引导条标题拆成「第一次来星桥？」与「四步看懂怎么互相点亮」两行，四步说明收紧到一行，展开后不再出现孤字换行；分享落地主卡提高标题、简介与邀请文案的字号对比度，手机端登录主按钮独占一行、两个次按钮等宽，修复窄屏按钮文字被挤压重叠的问题。
- **验证**：本地 `vite preview` 代理线上只读接口，用 Chromium 实拍并检查 1360 桌面、390 / 360 手机、项目详情、帮助弹窗、新手引导展开态与分享落地页，页面无控制台报错、无横向溢出；后端 `npm run typecheck && npm run build` 与前端生产构建均通过。

### 13. 公开项目页、站点地图与 README 徽章（0.0.3）

- **搜索引擎入口三件套**：新增 `GET /robots.txt`（允许抓取公开页、屏蔽 `/api/` 与 `/oauth/`，并指向 sitemap）与动态 `GET /sitemap.xml`（首页 + 所有已发布项目的 `/p/:owner/:repo` 公开页，随项目列表实时更新，缓存 5 分钟）。`sitemap.xml` 不再落到首页 HTML。
- **可被抓取的 `/p/:owner/:repo` 项目页**：服务端直接输出项目标题、简介、Canonical、Open Graph / Twitter Card、JSON-LD（`SoftwareSourceCode`，含仓库地址、主语言、作者、日期）、主语言与平台 / 本站 Star、Fork 数、主题标签、同作者其他项目，以及「在星桥打开并点亮」和「去 GitHub / Gitee 看仓库」入口；不存在的仓库返回带 `noindex, follow` 的品牌 404 页。Gitee 仓库使用 `?type=Gitee`。
- **README 动态徽章**：新增 `GET /badge/:id.svg`（Gitee 支持 `?type=Gitee`），暖纸 × 墨蓝 × 黄铜品牌样式，实时显示「本站帮点 N · 来递项目」，缓存 2 分钟并允许过期后回源；不存在的卡片返回 404 占位徽章。项目分享弹窗新增「README 徽章」预览与一键复制 Markdown（`[![StarBridge 星桥 · 本站帮点](徽章地址)](项目公开页)`），可粘贴到仓库 README。
- **路由与可访问性**：香港入口与北京源站 Nginx 都将 `/p/`、`/badge/`、`/robots.txt`、`/sitemap.xml` 反代到后端（公开页限流 600 次/分钟）；帮助弹窗新增「怎么把星桥徽章挂回我的仓库？」问答，更新公告记录 0.0.3 变化；README 徽章与项目公开页不改变原有 `/s/:id` 分享跳转行为。
- **验证**：后端冒烟测试扩到 80 项（新增 robots、sitemap、项目公开页、404 与动态徽章断言），CI 用 PostgreSQL 16 全量跑通；线上验证 `/robots.txt`、`/sitemap.xml`、`/p/badhope/starbridge`、`/badge/:id.svg` 与桌面 / 手机项目分享弹窗。

### 14. 安卓 / Windows 客户端与 PWA（0.0.4，历史版本）

- **Android 客户端**：`android/` 是一个不依赖 Gradle / AndroidX 的原生 WebView 外壳，APK 约 65 KB；站内导航与 GitHub / Gitee OAuth 登录留在应用内，外部仓库链接交给系统浏览器；主页面加载失败时显示暖纸色离线页「星桥暂时没有连上」，返回键先退网页、再按一次退出；配置了 `https://starbridge.badhope.top/*` 的 App Links，朋友发来的 `/s/:id` 分享链接可直接在 App 里打开。
- **Windows 客户端**：`desktop/` 是 Electron 桌面壳，提供 NSIS 安装包、单文件便携版与免安装 zip；记住窗口大小和位置、单实例运行、`F5` / `Ctrl+R` 刷新、`Alt+←/→` 后退前进、右键菜单，GitHub / Gitee 登录留在窗口内，其他链接用系统浏览器打开；连不上站点时显示「网络暂时走远了」离线页，网络恢复后自动回来。客户端加载线上站点，前端更新无需重装。
- **PWA 与安装入口**：新增 `manifest.json`、只缓存静态外壳的 Service Worker（断网时显示品牌离线页「星桥暂时没有连上」，不碰 `/api`、`/oauth`、`/s/`、`/p/`、`/badge/` 与动态地图）、192 / 512 / maskable 图标与 apple-touch-icon；页脚新增「下载 App」入口，帮助 FAQ 增加客户端与 PWA 说明。`frontend/public/.well-known/assetlinks.json` 托管 Android 包名与签名指纹，用于 App Links 校验。
- **版本与校验**：版本号统一升至 `0.0.4`（Android `versionCode=4`、`versionName=0.0.4`，包名 `top.badhope.starbridge`，minSdk 24 / targetSdk 34）。APK 使用本地私有 keystore 签名，`apksigner verify`（v2 / v3 签名）与 `aapt2 dump badging` 通过；Windows 安装包 / 便携版由 electron-builder 与 @electron/packager 产出，内嵌 `main.cjs`、`offline.html`、`assets/icon.ico` 与 `app.asar`，asar 内版本 `0.0.4`；Electron 客户端在 Linux 虚拟显示中实测加载线上项目广场并渲染 6 个项目卡片。当前环境没有安卓真机 / 模拟器与 Windows 实机，端到端真机登录流程留待安装后验证。

### 15. 子夜星图视觉与 PWA 品牌统一（2026-12-26）

- **视觉重做**：从暖纸浅底整体切换到「深靛夜空 × 暖纸星笺 × 琥珀星光」。深色夜空底叠加缓慢漂移的星点层，桌面端首页为 66px 衬线标题 + 星图轨道 + 桥形连线；导航、搜索、排序与新手引导统一为深色玻璃；主按钮、激活态与回 Star 按钮使用琥珀金渐变；项目卡改成暖纸星笺，带五色渐变徽记、顶部细高光、悬停抬升与更浓的星蓝阴影；发布卡加入极光、漂浮轨道与脉冲星标；手机端同步暗色导航、星轨页头与暖纸卡片。支持 `prefers-reduced-motion`，关键文字对比度均达到 AA。
- **交互细节**：支持 `animation-timeline: scroll()` 的浏览器会在吸顶导航底部显示青→金阅读进度线；侧栏「更新公告」补入最近动态并默认收起为最新 4 条，可展开全部 14 条；登录弹窗 GitHub 图标换成矢量图标。
- **品牌与 PWA 物料**：重绘 180 / 192 / 512 / maskable 图标为深靛夜空底 + 金色星桥（`imgs/logo.png` 与 favicon 同步）；分享封面 `frontend/public/og-cover.png` 换成 1200×630 子夜星图版；`manifest.json` 的 `background_color` / `theme_color` 与 `index.html` 的主题色、iOS 状态栏样式同步为深色；Service Worker 离线页改成同一套星夜视觉，缓存名切到 `starbridge-shell-night`。

### 16. v1.0.0：子夜星图正式版与全端刷新（2026-12-26）

- **版本进入 1.x**：前后端、桌面端、Android 与页脚版本统一为 `1.0.0`（Android `versionCode=100` / `versionName=1.0.0`），并重新打包 Android APK 与 Windows 安装版 / 单文件便携 exe / 免安装 zip；旧 0.0.4 安装包全部从 Release 移除，PWA 缓存名同步为 `starbridge-shell-1.0.0`。
- **服务端页面也换新**：`/p/:owner/:repo` 公开项目页、`/s/:id` 分享预览与 404 兜底页全部从旧暖纸色切换为「子夜星图」深靛夜空 + 玻璃卡 + 金色主按钮；动态 README 徽章 `/badge/:id.svg` 换成深蓝底金框样式，已经挂出的仓库徽章会自动随之更新。
- **清理旧物料**：删除不再引用的 `githubLogo.webp` 与旧 `icon.png`；侧栏 kicker、更新公告、项目详情主题标签等残留的「星图手记」/旧墨蓝配色全部改用新品牌文案与主题变量；Android / Windows 离线页、客户端图标也同步刷新。
- **检查与复验**：前端、后端 typecheck/build 通过；公开页、分享页、徽章、PWA manifest、Service Worker 离线页与客户端外壳均逐一验证。

- 后续界面细化：分享弹窗去掉重复的复制入口并统一暖金按钮；搜索空状态图标改暖金；广场里同作者的多仓库默认只展开第一个，3 个及以上时提供「展开其余 N 个仓库 / 收起」开关（搜索时自动全部展开，「我的仓库」保持平铺管理）。

### 17. 全仓代码体检与旧兼容清理（2026-12-27）

- **删除无消费者的旧接口**：移除旧版按时间排序的 `GET /api/card`、只返回用户信息且前端已不再使用结果的 `GET /api/user/@me`，以及对应的控制器、路由、仓储方法与启动中间件；`POST /api/card/quickstar` 统一更名为 `POST /api/card/star`，不保留旧路径别名。
- **前端 API 与死代码收口**：`getCard` 只保留「我的仓库」用途并更名为 `getMyCards`；移除 `fetchUserInfo` 与旧余额 Cookie 清理、`getOtherType`、`editConfirm`、`stripScript` / `validateEmail` / `validatePass` / `validateVCode`；删除无引用的 `lib/url.js`、`utils/math.js`、`utils/random.js`；分享工具的站内辅助函数不再对外导出。
- **代码质量**：后端通过 `tsc --noEmit`、`--noUnusedLocals --noUnusedParameters` 与生产构建；前端生产构建通过；冒烟测试同步迁移到 `/api/card/grouped`、`/api/card/return-favorites` 鉴权与 `/api/card/star`，文档与部署检查示例同步刷新。
- **保留的必要机制**：`ensureSchema()` 的幂等补列与建表（服务已上线数据库的增量结构）、`/s/:id` → `/#/?card=id` 分享落地、Gitee 可选接入与 GPL-3.0 上游署名均不属于旧兼容，予以保留。
### 18. 深挖修复（2026-12-27）

- **仓库元数据重试与列表可用性**：新增 `cards.repo_meta_failed`（`createTables.sql` 与 `ensureSchema()` 同步）；拉取失败时保留旧快照、记录失败标记，10 分钟后重试，不再把失败尝试当成 12 小时成功缓存；列表/详情的元数据补全最多等待 2.5 秒，超时先返回旧快照，后台继续刷新，避免 GitHub 抽风时拖住整页接口。
- **Star / Fork 错误识别**：只按后端错误码 `ALREADY_STARRED` / `ALREADY_FORKED` 走「已帮点 / 已 Fork」分支，修复达到每日 Star 上限（`STAR_DAILY_LIMIT` 文案里也含「已经帮」）时被误标为已帮点的问题；回赞卡片遇到重复 Star 也用提示而不是报错。
- **回赞提醒与轮询竞态**：`ReturnNotifier` 在标记已读请求进行中收到新提醒时，会在上一次完成后继续补标最新已读位置，不再卡在「永远未读」；桌面与移动端回赞轮询加入请求序号，旧响应不会覆盖新状态。
- **分组折叠与时间显示**：折叠分组 key 改为「作者名 + 首个仓库 id」，同名作者互不串折叠；相对时间遇到无效/未来时间返回「刚刚」或空串，不再出现 `NaN天前`。
- **其他硬化**：退出登录网络失败不再产生未处理异常并提示重试；前端 Cookie 工具补编码与 HTTPS `Secure`，移动端识别补充 iPadOS 桌面 UA；公开页 `siteBase` 校验 Host 格式，OAuth `state` 使用常量时间比较，会话 id 限制为 PostgreSQL `bigint` 范围；编辑/删除按钮按卡片自身平台类型调用接口；移除未使用的 `coins` / `minus` 图标。
- **验证**：本地 `vite preview` + Playwright 验证每日上限提示正确、`我的仓库` 汇总加载且不请求 `/api/user/@me`、同名作者折叠互不影响、手机 UA 正确进入 `#/mobile`、未读回赞在标记进行中更新会补发第二次已读；后端 typecheck / 严格未使用检查与前端构建通过，CI 冒烟通过。
### 19. 模块完整度补充：发布归属、最新发布排序与一键筛选（2026-12-27）

- **发布归属校验**：新增仓库发布时校验归属——仓库作者必须与当前登录账号一致；GitHub 组织仓库会再用当前用户令牌检查 `permissions.admin / maintain / push`，有推送权限的维护者也可发布；不通过返回 403 `REPO_NOT_OWNED`。编辑仍沿用「仓库地址发布后不可修改」，不额外触发校验。发布弹窗、帮助 FAQ 与使用公约说明同步更新。
- **广场新增「最新发布」排序**：`GET /api/card/grouped` 的 `sort` 增加 `newest`，作者按组内最新 `created_at` 排序、组内仓库按 `created_at` 倒序；桌面与手机端排序切换同步增加「最新发布」，原有 `active / stars / forks` 不变。
- **语言与主题一键筛选**：桌面与手机端卡片的语言标签改为可点击筛选按钮，项目详情里的主题标签也可点击，点击后直接按该语言 / 主题搜索并回到广场结果；卡片组件新增 `filter` 事件由视图统一接到现有搜索逻辑。
- **验证**：后端 typecheck / 严格未使用检查与前端构建通过；冒烟新增「不能发布他人名下仓库」与 `sort=newest` 排序断言；本地 `vite preview` + Playwright 验证最新发布排序请求、语言标签筛选、详情主题筛选与 360/390px 无横向溢出。
### 20. 「我的仓库」补齐收到帮助明细（2026-12-27）

- **新增 `GET /api/card/received?type=GitHub`**：返回当前登录用户收到的 Star / Fork 记录（最近各 50 条），包含项目标题、简介、帮点 / Fork 的伙伴公开昵称、头像与时间；只返回当前仍存在的仓库，不泄漏 `userId`；未登录 401，跨账号类型 403。
- **我的仓库总览可点开**：「收到帮点」「收到 Fork」两张统计卡改成按钮，点「明细」打开「收到的帮助」弹窗并直接定位到 Star 或 Fork 页签；弹窗复用互助记录组件，按模式显示收到的帮助 / 我帮过的项目，展示伙伴头像（失败回退首字母）、项目链接、来源与时间。
- **帮助 FAQ 与更新公告同步**；`help` 说明如何查看谁帮过你和哪个项目。
- **验证**：后端 typecheck / 严格未使用检查、前端构建通过；冒烟新增收到帮助鉴权、数据内容、不泄漏 userId 与空列表断言；本地 Playwright 验证收到帮点 / Fork 两个页签内容、头像与空态、手机端无横向溢出。

### 21. 细节打磨：移动发布入口、窄屏与状态复位（2026-12-28）

- **修复默认开源/下载入口丢失**：`config.js` 的 `VITE_REPO_URL` 在未注入环境变量时默认指向 `https://github.com/badhope/starbridge`（显式空串仍可隐藏）；线上页脚、帮助、侧栏「本站已开源」与移动抽屉的开源仓库 / 下载 App 链接全部恢复。
- **移动端发布入口重排**：移除右下角 fixed 悬浮「发布仓库」按钮，改为「我的仓库」顶部流内全宽金色按钮 + 账户抽屉中的发布入口（带副标题），避免遮挡卡片标题；页脚底部留白从 `106px` 收回 `34px`，空态文案同步更新。
- **320px 窄屏修复**：排序条在 ≤380px 缩小间距与字号，4 个排序项不再裁切；「我的仓库」总览在 ≤340px 改为单列，避免「收到帮点 / 收到 Fork / 我帮过的项目」与「明细」按钮互相挤压换行。
- **筛选与弹层细节**：在「我的仓库」点卡片语言或详情主题会切回广场搜索结果（`myrepo: false`）；再次打开项目详情、帮助与公约弹窗时滚动位置回到顶部；活动弹窗收到模式的 kicker 固定为「互助手记」；卡片语言按钮与详情主题标签点击高度增大到 32px / 28px。
- **兜底路由**：未知 hash 路径重定向回广场（移动端守卫转到移动版）并保留分享参数，不再落到空白页。
- **其他细节**：移动端回赞 Toast 改为两行布局（头像 + 文案 / 操作按钮 + 关闭），标题不再被截断；Gitee 未启用时隐藏头部无意义的单平台切换；手机端搜索与表单单输入框保持 16px 防止 iOS 聚焦放大，搜索框支持中文输入法组合事件；公开项目页在 320px 下头部导航、仓库标题不再断行；我的仓库收到明细列表修复同仓库多人帮点时的 `v-for` key 冲突。
- **验证**：本地 `npm run build`、后端 typecheck / 严格检查、冒烟 80+ 项与 CI 通过；Playwright 覆盖桌面 1440 / 1280 / 1024 / 900 / 768 与移动 390 / 360 / 320、登录 Mock、弹窗键盘焦点与 Esc 关闭、未知路由；线上部署后复验页脚链接、移动「我的仓库」、抽屉发布弹窗、320px 排序与 `/s/7` 分享落地。

### 22. 全仓质量审计：模块合并、生态替换与数据一致性（2026-12-28）

- **手写实现替换为成熟生态**：前端 `AppIcon.vue` 从手写 SVG 图标集改为 `lucide-vue-next` 映射封装（保持 `name/size/strokeWidth` 调用方式）；手写 Service Worker 与 `offline.html` 改为 `vite-plugin-pwa` + Workbox 自动生成（预缓存 19 项静态壳、`autoUpdate`、清理旧缓存，不缓存 `/api`、`/oauth`、`/s/`、`/p/`、`/badge`、`robots.txt`、`sitemap.xml`，`main.js` 负责清理旧版 `starbridge-shell-*` 缓存）；后端限流改用 `rate-limiter-flexible` 的 `RateLimiterMemory`（窗口到期自动回收），头像 LRU 缓存改用 `lru-cache`（有界 + TTL）。
- **桌面 / 移动重复组件合并**：原先各写一份的 Star / Fork / 编辑 / 删除 / 发布按钮与编辑 / 发布弹窗合并到 `components/actions/Repo*Button.vue`、`components/RepoEditDialog.vue`、`components/RepoPublishDialog.vue`，用 `mobile` prop 适配桌面与移动样式/全屏弹窗；删除 14 个重复文件；回赞提醒的桌面 / 移动组件共用 `mixins/return_favorites.js`。
- **移动端补上更新公告入口**：公告数据抽到 `data/notices.js`，桌面侧栏与新增的 `NoticeDialog` 共用同一数据源；移动端账户抽屉与页脚都加入「更新公告」，可查看完整时间线。
- **后端逻辑与数据一致性**：
  - 项目详情 `ownerCardCount` 改为独立计数，作者项目超过 12 个时返回真实总数；前端显示真实总数并提示列表只展示最近 12 个。
  - 回赞提醒的 `claims` / `backs` / 总数 / 待回数及 `getUserStarred` / `getUserForkedCardIds` 统一 join 现存 `cards`，已删除仓库上的历史 Star / Fork 不再计入回赞次数或操作状态。
  - 发布卡片增加 `(type, user_id, lower(title))` 唯一索引（`createTables.sql` 与 `ensureSchema` 同步），预检查改为大小写不敏感，并捕获 PostgreSQL `23505` 处理并发重复发布。
  - 退出登录由 `GET /oauth/:type/logout` 改为 `POST /oauth/:type/logout`，前端同步改为 POST，旧 GET 入口移除。
- **自托管 / Docker 配置补缺**：`frontend/Dockerfile` 补 `COPY public`，并传入 `VITE_GITEE_ENABLED`；`docker-compose.yml` 补传 `PUBLIC_SITE_URL`、`GITHUB_PROXY_URL`、`GITHUB_HTTP_TIMEOUT_MS`、`STAR_*` 与 `VITE_GITEE_ENABLED`；`.env.example` 同步补充。
- **验证**：前端构建通过；本地 Playwright 验证 Lucide 图标、移动端更新公告弹窗/抽屉入口、合并后的移动端 Star/Fork 按钮；PWA 验证注册、预缓存 19 项、清理旧缓存与断网后应用壳可打开；后端 typecheck / 严格未使用检查与构建通过；冒烟测试新增唯一索引、大小写重复发布、作者项目真实总数、删除仓库后回赞统计、POST 退出登录等断言，并在 CI 中运行。

### 23. 深挖全模块：继续用成熟生态替换手写实现（2026-12-29）

- **前端生态替换**：`lib/cookie.js` 手写 Cookie 读写改为 `js-cookie`（仍保留 `SameSite=Lax` 与 HTTPS `Secure`）；`lib/client.js` 手写设备 UA 正则改为 `is-mobile`（开启平板与 iPadOS 触控特征识别）；`utils/time.js` 手写相对时间差改为 `timeago.js`（中文 locale，保持「3 分钟前 / 刚刚」文案）；`lib/share.js` 手写的 `execCommand` 剪贴板兜底改为 `copy-to-clipboard`（优先 Async Clipboard API，自动回退）。
- **后端生态替换**：公开页与分享页手写 HTML 转义改为 `escape-html`（消除安全关键的自维护转义表）；仓库元数据补全的手写并发池改为 `@supercharge/promise-pool`；列表等待预算的手写 `setTimeout` Promise 改回 Node 原生 `timers/promises`（`ref: false`，不拖住进程退出）。
- **桌面 / 移动重复逻辑合并**：项目广场的数据加载、筛选、排序、卡片状态同步抽取到 `mixins/plaza.js`，桌面与移动视图只保留模板、组件注册和登录态差异；回赞提醒两份重复脚本合并到 `mixins/return_favorites.js`。
- **刻意保留的手写部分**：Android 原生 WebView 外壳、Electron 主进程导航守卫与窗口状态、生产 CONNECT 白名单代理、PostgreSQL 仓储 SQL 与 `ensureSchema()` 都属于强定制 / 零依赖小体量实现，替换成框架会引入更大依赖与迁移风险，因此不强行套库。
- **验证**：前端构建与本地 Playwright（桌面 1440 / 移动 390）通过，覆盖 js-cookie 登录态、is-mobile 路由、timeago 相对时间、剪贴板复制、帮助/分享/公告与回赞；后端 typecheck、严格未使用检查与构建通过；冒烟测试补充分享页 HTML 注入转义断言，CI 全绿后部署线上。

### 24. 再深挖一层：服务端模板化与剩余好用的生态替换（2026-12-29）

- **服务端页面改用 Eta 模板**：`share.ts` / `public.ts` 里手写拼接的 HTML、SVG、sitemap 字符串全部迁到 `backend/src/templates/*.eta` + `partials/head_meta.eta` + 外置 CSS；依赖 Eta 自动 HTML/XML 转义，公开页、分享页、404、徽章与站点地图共用同一套 SEO 头与样式，新增页面不用再手写转义。`npm run build` 通过 `scripts/copy-templates.mjs` 把模板复制进 `dist/templates`，开发 / 生产 / Docker 路径一致。
- **JSON-LD 安全序列化**：手写 `JSON.stringify + replace('<')` 改为 `serialize-javascript`（`isJSON: true`），统一转义 `<`、`/`、`U+2028/U+2029`，避免内联脚本被截断；同时移除上一轮直接依赖的 `escape-html`。
- **前端继续用生态替代小轮子**：`PlazaTools.vue` 手写 `setTimeout` 搜索防抖改为 `es-toolkit` 的 `debounce`（统一取消与卸载清理）；`GuideBanner.vue` 手写 `localStorage` 读写与 `matchMedia` 判断改为 `@vueuse/core` 的 `useStorage` / `useMediaQuery`，存储不可用与响应式断点由库兜底。
- **验证**：后端 typecheck / 严格检查 / 构建与模板单测通过（分享页转义、公开页 JSON-LD 可解析、徽章、sitemap、404 全匹配）；前端构建通过；本地 Playwright 验证新手引导展示/收起/持久化、搜索防抖与回车立即搜索、移动端折叠状态，无页面报错；CI 全绿后部署线上。

### 25. 前端请求层迁移到 ofetch（2026-12-29）

- **axios → ofetch**：前端 `api.js` 与 `main.js` 的 axios 依赖整体移除，改用 `ofetch.create({ credentials: 'include', retry: 0 })`（基于原生 fetch，自动解析 JSON、统一携带站内 Cookie、关闭自动重试保持写接口幂等语义）；`postForm` 统一处理 URLSearchParams 表单，错误信息改读 `error.data.code/message`，原有 13 个接口封装与返回结构保持不变。
- **体积收益**：前端构建主入口 `index-*.js` 从 399.07 kB（gzip 140.99 kB）降到 336.01 kB（gzip 118.32 kB），Workbox 预缓存总量从 1618.93 KiB 降到 1566.22 KiB（约减少 52.7 KiB），首屏与离线安装更轻。
- **验证**：前端构建通过；本地 Playwright mock 验证搜索、回赞、登录态、复制、公告、新手引导，并专门验证 Star POST 表单 `type=GitHub&cardId=7`、429 `STAR_DAILY_LIMIT` 错误文案与按钮状态；线上部署后复验首页、详情、分享页与手机端。

### 26. PWA 体验增强：安装引导、快捷方式与系统分享目标（2026-12-29）

- **安装到桌面**：`lib/pwa.js` 监听 `beforeinstallprompt` / `appinstalled`（避免浏览器自动横幅干扰，统一在 `main.js` 早期注册），桌面页脚、手机页脚与移动端账户抽屉在可安装时显示「安装到桌面 / 安装星桥到桌面」按钮，独立窗口模式下自动隐藏；`AppIcon` 补 `download` 图标。
- **应用快捷方式与系统分享**：`public/manifest.json` 增加 `shortcuts`（项目广场 `/`、我的仓库 `/#/mobile`）与 `share_target`（GET `/`，参数 `title / text / url`）；`lib/share_target.js` 负责从系统分享参数中提取 GitHub / Gitee 仓库链接并清理地址栏，`mixins/plaza.js` 在广场挂载后通过 `openPublish` 事件通知桌面侧栏发布按钮或移动端账户抽屉的发布弹窗；`RepoPublishDialog.openPage(prefill)` 支持预填仓库地址，未登录时把链接暂存 `sessionStorage`，完成 OAuth 登录回来自动继续打开发布框。
- **帮助同步**：帮助 FAQ 的客户端问答补充「安装到桌面」和安卓系统分享仓库链接的说明。
- **验证**：前端构建通过；本地 Playwright 验证桌面 / 手机安装按钮随 `beforeinstallprompt` 出现、点击触发 prompt 并隐藏，桌面与手机分享目标（已登录）自动打开预填发布框并清理地址栏，访客分享后登录自动继续预填，正常发布按钮仍可用，无页面报错；CI 全绿后部署线上。

### 27. 分享二维码与 PWA 应用角标（2026-12-29）

- **分享弹窗二维码**：引入零依赖轻量库 `uqr`，ShareDialog 的分享链接旁新增「二维码 / 收起二维码」切换；首次点开时才按需加载 `uqr` 分包（约 10.6 kB min），用 SVG 转 data URL 展示（不使用 `v-html`），项目分享与整站分享都会生成对应链接二维码；切换分享对象或重新打开时自动复位。
- **PWA 应用角标**：`lib/pwa.js` 新增 `syncAppBadge`，借助 Badging API 在已安装应用中显示待回 Star 人数；`ReturnNotifier` 每次收到回赞数据时同步角标，回完或未登录时清除，不支持的环境静默跳过。
- **帮助 / 公告同步**：帮助 FAQ 补充分享弹窗二维码与安装后角标说明；公告增至 23 条。
- **验证**：前端构建通过（二维码分包 10.57 kB min / gzip 4.03 kB，未点开二维码时不加载）；本地 Playwright 验证桌面 / 手机分享弹窗二维码正常生成显示、重开复位、无横向溢出，Badging API 在 pending=2 时调用 `setAppBadge(2)`、pending=0 时调用 `clearAppBadge()`；CI 全绿后部署线上。

## 下载客户端（Android / Windows / PWA）

所有安装包发布在 [GitHub Releases](https://github.com/badhope/starbridge/releases/latest)：

- **Windows**：`StarBridge-Setup-1.0.0-win-x64.exe`（安装版，可选目录、创建桌面和开始菜单快捷方式）；`StarBridge-1.0.0-win-x64-portable.exe`（单文件便携版）；`StarBridge-1.0.0-win-x64-portable.zip`（免安装目录版，解压后运行 `StarBridge.exe`）。
- **Android**：`StarBridge-1.0.0-android.apk`（Android 7.0 及以上；首次安装需在系统设置里允许「安装未知来源应用」）。
- **网页版 / PWA**：直接打开 [starbridge.badhope.top](https://starbridge.badhope.top)；Chrome / Edge 地址栏可「安装 StarBridge」，Android Chrome 菜单可「添加到主屏幕」，图标与独立窗口由 manifest + Service Worker 提供。

也可以自行构建：Android 见 [`android/README.md`](android/README.md)，Windows 见 [`desktop/README.md`](desktop/README.md)。客户端只是更顺手的入口，账号、项目与回赞记录仍与网页版实时同步；互 Star 本身需要联网，不能离线操作。

## 技术栈

- 前端：Vue 3 + Vite 8 + Element Plus + Vue Router（hash 模式）+ `ofetch` + Lucide 图标（`lucide-vue-next`）+ `js-cookie` / `is-mobile` / `timeago.js` / `copy-to-clipboard` / `@vueuse/core` / `es-toolkit` / `uqr`（分享二维码，按需加载）；PWA 由 `vite-plugin-pwa`（Workbox）生成；按 UA 自动进入桌面版 / 移动版。
- 后端：Koa 3 + @koa/router + koa-body + TypeScript 5.9 + pg + PostgreSQL + `eta`（服务端模板自动转义）+ `serialize-javascript`（JSON-LD 安全序列化）+ `@supercharge/promise-pool` + `rate-limiter-flexible`（接口限流）+ `lru-cache`（头像缓存）；仓库元数据与 OAuth 通过 axios 访问 GitHub / Gitee；Node 22+ 运行。
- 数据库：PostgreSQL（初始化脚本 `backend/createTables.sql`）。
- 部署：线上采用 **香港 443 入口 → SSH 反向隧道 → 北京源站（Nginx 标准 HTTPS + 用户态 Node 后端 + PostgreSQL）**；仓库同时保留 Docker Compose（PostgreSQL + 后端 + Caddy）供自托管选用，详见 [`deploy/production/README.md`](deploy/production/README.md)。

## Docker Compose 自托管（可选）

前提：一台装了 Docker 与 `docker compose` 插件的服务器，一个已把 A 记录解析到服务器的域名，防火墙放行 80 / 443。

```bash
# 1. 把本仓库推到你自己的 GitHub / Gitee，然后在服务器上克隆
git clone <你的仓库地址> starbridge && cd starbridge

# 2. 生成部署配置
cp .env.example .env
# 编辑 .env：至少改 SITE_ADDRESS、POSTGRES_PASSWORD、COOKIE_SECRET
# 生成 COOKIE_SECRET：openssl rand -hex 32

# 3. 配置 GitHub OAuth App（https://github.com/settings/developers）
#    Homepage URL:              https://你的域名
#    Authorization callback URL: https://你的域名/oauth/github/callback
#    把 Client ID / Client Secret 填到 .env 的 GITHUB_CLIENT_ID / GITHUB_CLIENT_SECRET
#    并确认 GITHUB_CALLBACK_PATH / GITHUB_REDIRECT_PATH 与域名一致

# 4. 启动
docker compose up -d --build
docker compose ps          # 三个服务都 healthy / running 即可
docker compose logs -f web # 看 Caddy 是否成功签发证书

# 5. 打开 https://你的域名
```

几个注意点：

- **`POSTGRES_PASSWORD` 只在数据库首次初始化时生效**；请第一次启动前就定好。若之后要改，需要进数据库执行 `ALTER USER starbridge PASSWORD '...'` 并同步改 `.env` 里的连接串密码。建议密码只用字母数字，避免连接串转义问题。
- 没填 `GITHUB_CLIENT_SECRET` 时站点仍能启动浏览，但点登录会返回 `503 GitHub 登录尚未配置`。
- Gitee 登录可选：在 https://gitee.com/oauth/applications 创建应用，回调填 `https://你的域名/oauth/gitee/callback`，再填 `GITEE_*` 即可。
- 本地先不配域名试跑：`.env` 里 `SITE_ADDRESS=:80`，`docker compose up -d --build`，浏览器访问 `http://服务器IP` 即可（但 OAuth 回调地址必须和你访问的地址一致）。
- Caddy 证书保存在 `caddy_data` 卷里；若反复调试域名解析，可用 `docker compose logs web` 看 ACME 日志。

### 环境变量速查

| 变量 | 说明 |
| --- | --- |
| `SITE_ADDRESS` | Caddy 站点地址：生产填域名；本地 http 填 `:80` |
| `POSTGRES_PASSWORD` | PostgreSQL 密码，首次启动前设定 |
| `COOKIE_SECRET` | 会话 Cookie 签名密钥，生产必填，修改后全体用户需重新登录 |
| `GITHUB_CLIENT_ID` / `GITHUB_CLIENT_SECRET` | GitHub OAuth App 凭据 |
| `GITHUB_CALLBACK_PATH` | 必须是标准 HTTPS 地址 `https://你的域名/oauth/github/callback`（不带端口） |
| `GITHUB_REDIRECT_PATH` | 登录成功后跳回的前端地址，如 `https://你的域名/` |
| `GITEE_*` | 同上，Gitee 可选 |
| `CORS_ORIGIN` | 额外允许跨域的前端地址，逗号分隔；同域部署留空 |
| `PUBLIC_SITE_URL` | 分享页与 OG 里的公开站点地址，如 `https://starbridge.badhope.top`；留空时按请求 Host 推断 |
| `GITHUB_PROXY_URL` | 可选，GitHub 访问不稳定时经本机 HTTP CONNECT 代理访问 `github.com` / `api.github.com` |
| `GITHUB_HTTP_TIMEOUT_MS` | 单次 GitHub 请求超时（毫秒），默认 `15000` |
| `STAR_DAILY_LIMIT` / `STAR_PER_MINUTE_LIMIT` / `STAR_MIN_INTERVAL_MS` | Star 风控护栏：每日上限 / 每分钟频率 / 最小间隔，默认 `15` / `5` / `3000` |
| `VITE_SITE_NAME` | 站点名，默认 `StarBridge` |
| `VITE_REPO_URL` | 页脚/公告“本站已开源”链接；官方构建未设置时默认 `https://github.com/badhope/starbridge`，自托管显式留空可隐藏图标 |
| `VITE_GITEE_ENABLED` | 是否展示 Gitee 登录入口，默认 `false`；需后端同时配置 `GITEE_*` |

## 生产部署（无 Docker，2GB 小内存服务器）

当前线上采用 **香港 443 入口 → SSH 反向隧道 → 北京源站（Nginx 标准 HTTPS + 用户态 Node 后端 + PostgreSQL）**，不依赖 Docker，国内可直接用标准 443 访问：

- 线上地址：**https://starbridge.badhope.top**
- 域名：A 记录指向香港入口 `83.229.127.54`，避开未备案域名直连大陆 443 的 SNI 拦截；业务与数据仍只在北京源站 `152.136.227.85`
- 香港入口：Nginx 监听 `80` / `443`，HTTP 跳转 HTTPS、HTTP-01 自动续期证书；`443` 普通请求反代到 SSH 反向隧道的 `127.0.0.1:18444`，`/s/` 分享预览及 `/p/`、`/badge/`、`/robots.txt`、`/sitemap.xml` 经 `127.0.0.1:18445` 直连北京后端，`/index.html` 在入口设置 `Cache-Control: no-cache, must-revalidate`
- 反向隧道：北京 `starbridge-hk-tunnel.service`（ubuntu `systemd --user`）断线自动重连，把香港回环 `18444` 转发到北京源站 Nginx `443`、`18445` 转发到北京后端 `3051`
- 北京源站：Nginx 提供静态前端 + `/api`、`/oauth`、`/s/`、`/p/`、`/badge/`、`/robots.txt`、`/sitemap.xml` 反代到 `127.0.0.1:3051`，并为 `index.html` 设置 `Cache-Control: no-cache, must-revalidate`（作为直连后备）；后端 `starbridge-public-backend.service`（ubuntu `systemd --user`），前端在 `/home/ubuntu/starbridge-public/frontend`
- 证书：香港入口 Let's Encrypt HTTP-01（`certbot.timer` 自动续期）；北京源站 Let's Encrypt DNS-01（`starbridge-cert-renew.timer` 自动续期并重载 Nginx）

完整架构、配置文件和运维命令见 [`deploy/production/README.md`](deploy/production/README.md)。

## 本地开发

要求：Node.js ≥ 22.12，PostgreSQL ≥ 14。

```bash
# 1. 建库并导入表结构
createdb starbridge   # 或自行建库
psql -d starbridge -f backend/createTables.sql
# 若本地数据库用户不是当前系统用户，可在 POSTGRES_DATABASE_URL 里写完整连接串

# 2. 后端
cd backend
cp .env.example .env.development
# 编辑 .env.development：POSTGRES_DATABASE_URL、COOKIE_SECRET、GITHUB_*、CORS_ORIGIN=http://localhost:5173
npm install
npm run dev            # http://localhost:3050，tsx watch 热重载

# 3. 前端（另开一个终端）
cd frontend
cp .env.example .env.development
npm install
npm run dev            # http://localhost:5173，/api 与 /oauth 自动代理到 3050

# 4. 打开 http://localhost:5173
```

本地 OAuth 调试时 GitHub 回调需要能回连到你的机器，通常用 `http://localhost:3050/oauth/github/callback` + `GITHUB_REDIRECT_PATH=http://localhost:5173` 即可（GitHub 允许 localhost 回调）。

### 构建与测试

```bash
cd backend
npm run typecheck      # tsc --noEmit
npm run build          # 输出 dist/
npm start              # NODE_ENV=production node dist/app.js

# 冒烟测试（会清空数据库业务表，仅用于测试库！需先 build 并启动后端）
BASE_URL=http://127.0.0.1:3050 \
POSTGRES_DATABASE_URL=postgresql://starbridge:starbridge@127.0.0.1:5432/starbridge \
COOKIE_SECRET=test-secret-for-local-run \
npm run test:smoke

cd ../frontend
npm run build          # 输出 dist/，可直接交给任意静态服务器
npm run preview        # 本地预览构建产物（带 /api 代理）
```

仓库内置 GitHub Actions（`.github/workflows/ci.yml`）：在带 PostgreSQL 16 服务的 Ubuntu runner 上安装并构建前后端，启动后端执行完整冒烟测试。

`backend/scripts/smoke-test.mjs` 覆盖以下检查：数据库已移除货币字段、Cookie 签名与伪造防护、账号类型越权、免费发布、改卡 / 删卡归属校验与历史互助保留、帮点 Star、多人帮点、重复帮点与并发重复约束、按作者分组列表（不泄漏 userId、`isOwner` / `starred` 状态）、按作者分组搜索与排序、仓库元数据与 Fork、我的互助总览与互助记录、项目详情（帮点伙伴与同作者其他项目且不泄漏 userId）、CORS 白名单、分享预览页 `/s/:id` 的 OG 元信息与 404 处理、`robots.txt`、`sitemap.xml`、项目公开页 `/p/:owner/:repo` 的标题 / OG / JSON-LD / 同作者项目 / 404、动态 SVG 徽章、头像代理域名/协议白名单、写接口限流 429，以及按次数 1:1 对等的回 Star 提醒（含对方暂无可回仓库、新发布仓库后立刻可回等边界）。**真实 GitHub / Gitee 一键 Star 需要配置你自己的 OAuth App 并用真实账号登录测试**；冒烟测试里对「外部 Star 失败」路径做了验证（返回 502 且不写 `user_star`）。

## 接口一览

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| GET | `/oauth/github/login` | 跳转 GitHub 授权（`/oauth/gitee/login` 同理） |
| GET | `/oauth/github/callback` | OAuth 回调，写签名会话并跳回前端 |
| POST | `/oauth/:type/logout` | 退出登录，清空会话 Cookie（状态变更接口，旧的 GET 入口已移除） |
| GET | `/api/card/grouped?type=GitHub&page=1&sort=active` | 发现页按作者分组的仓库列表（4 位作者/页，同一作者的全部仓库放在同一组不跨页），含作者 `name/avatar`、`isOwner` 与卡片 `starred`；`sort` 支持 `active`（最近活跃）、`newest`（最新发布）、`stars`（帮点最多）、`forks`（Fork 最多） |
| GET | `/api/card/@me?type=GitHub&start=0` | 我的卡片与互助总览 `summary` |
| GET | `/api/card/return-favorites?type=GitHub` | 回 Star 提醒：谁帮过我、帮点次数、我已回次数、对方可回 Star 的仓库；只统计当前仍存在的仓库，已删除仓库上的历史 Star 不再计入；`pending` 为还差回 Star 且有仓库可回的人数；`unseen` / `unseenData` 为未读新帮点；`quota` 为今日 Star 配额 |
| POST | `/api/card/return-favorites/seen?type=GitHub` | 标记回赞提醒已读，之后新帮点才会再次弹窗 |
| GET | `/api/card/activity?type=GitHub` | 我的互助记录：我帮点过的 Star 与我 Fork 过的仓库（最近 50 条） |
| GET | `/api/card/received?type=GitHub` | 我收到的帮助：谁帮点 / Fork 了我的哪个仓库与时间（最近各 50 条，不泄漏 userId） |
| GET | `/api/card/detail?type=GitHub&cardId=1` | 项目详情：完整项目信息、最近帮点 / Fork 伙伴（各最多 8 位）、同作者其他项目（最多展示最近 12 个，`ownerCardCount` 为真实总数）与当前登录者操作状态 |
| POST | `/api/card` | 发布 / 修改卡片（`cardId` 存在即修改），只需要 `title` 与选填 `context`，需要登录 |
| GET | `/s/:id?type=GitHub` | 项目分享预览页：输出项目级 OG / Twitter 元信息并跳转站内 `/#/?card=id`；失效链接返回品牌 404 页 |
| GET | `/p/:owner/:repo?type=GitHub` | 可被抓取的项目公开页：服务端直出标题、简介、Canonical、OG、JSON-LD、同作者项目与帮点入口；未收录返回 404 |
| GET | `/badge/:id.svg?type=GitHub` | 动态 SVG README 徽章，显示本站帮点数并可点击跳转项目公开页 |
| GET | `/robots.txt` | 允许抓取公开页、屏蔽 `/api/` 与 `/oauth/`，声明 sitemap 地址 |
| GET | `/sitemap.xml` | 动态站点地图：首页与所有已发布项目的 `/p/:owner/:repo` 公开页 |
| GET | `/api/avatar?src=<url>` | 头像代理：只允许官方头像域名的 HTTPS 图片，带回退与内存缓存 |
| DELETE | `/api/card?type=GitHub&cardId=1` | 删除卡片，保留历史 `user_star` 互助记录 |
| POST | `/api/card/star` | 用当前用户 OAuth 授权帮对方 Star，并记录一次互助 |
| GET | `/api/health` | 健康检查（含数据库探测） |

写接口（发布/编辑、删除、帮点 Star、Fork）带进程内限流，超限返回 HTTP 429 `{ "code": "RATE_LIMITED" }` 与 `Retry-After`；Star 还有服务端风控护栏：每日 15 次、每分钟 5 次、两次间隔至少 3 秒，超限分别返回 `STAR_DAILY_LIMIT` / `STAR_TOO_FAST` / `RATE_LIMITED` 与 `Retry-After`。公开页与徽章为 600 次/分钟，`/s/:id` 为 180 次/分钟。

纯互 Star 规则：发布仓库免费；每个用户对同一卡片只能帮点一次，但同一卡片可以被任意多人帮点；卡片上的 `starCount` 是帮点人数；回 Star 提醒按 1:1 对等计数，对方帮过我 N 次，我帮回去 N 次才标记为已回。

回 Star 提醒（`/api/card/return-favorites`）只展示提醒，**不会后台自动 Star**：当别人帮过你的仓库、而对方还有你未帮点过的仓库时，会在侧栏 / 移动端显示「一键回 Star」；只有你本人点击才会调用 `/api/card/star`，用你的 OAuth 授权去 Star 对方。若对方暂时没有未帮点过的仓库，会归类为「暂无可回 Star 的仓库」，不占用可操作待回人数。

## 目录结构

```
.
├── backend/                 后端（Koa 3 + TypeScript）
│   ├── src/
│   │   ├── auth/session.ts  签名会话 / OAuth state Cookie
│   │   ├── controller/      OAuth、卡片、分享预览、公开项目页 / 徽章与头像代理控制器
│   │   ├── middleware/      鉴权、写接口限流中间件
│   │   ├── routers/         路由（含 /s/:id、/p/:owner/:repo、/badge/:id.svg、robots/sitemap 与 /api/avatar）
│   │   ├── stores/          PostgreSQL 仓储（单例连接池 + 事务）
│   │   ├── app.ts           入口、CORS、错误处理、健康检查
│   │   ├── config.ts        环境变量加载
│   │   ├── errors.ts        业务错误类型
│   │   ├── templates/       Eta 服务端页面模板与样式（分享页、公开页、徽章、sitemap）
│   │   ├── utils/           公开页路径、站内链接与模板渲染工具
│   │   └── types.ts         类型定义
│   ├── scripts/smoke-test.mjs 与 copy-templates.mjs（构建时复制模板）
│   ├── createTables.sql     数据库表结构
│   ├── Dockerfile
│   └── .env.example
├── frontend/                前端（Vue 3 + Vite 8 + Element Plus）
│   ├── src/
│   │   ├── desktop/ mobile/ 桌面端 / 移动端组件
│   │   ├── views/           两个入口页
│   │   ├── components/      品牌矢量标 BrandMark、品牌组合 BrandLogo、线性图标 AppIcon
│   │   ├── api/             接口与登录态封装
│   │   ├── lib/             工具（bus、消息提示、分享与剪贴板、头像代理、设备判断）
│   │   ├── mixins/          桌面 / 移动共用的广场与回赞逻辑
│   │   ├── assets/          设计 token / 全局样式（styles/app.scss）、图片与基础文案
│   ├── public/              静态资源（og-cover.png、manifest.json、icons/；sw.js 与 Workbox 运行时由 vite-plugin-pwa 构建生成到 dist/）
│   │   ├── config.js        运行时配置（VITE_*）
│   │   └── main.js
│   ├── Caddyfile            静态站点 + /api /oauth 反代 + 自动 HTTPS
│   ├── Dockerfile
│   └── .env.example
├── android/                 Android WebView 客户端（aapt2 + javac + d8 构建，无 Gradle 依赖）
├── desktop/                 Windows Electron 客户端（安装包 / 便携版 / zip 打包）
├── imgs/                    品牌图与界面预览
├── deploy/production/       香港入口 + 北京源站生产配置与运维说明
├── .github/workflows/ci.yml PostgreSQL 服务 + 构建 + 冒烟测试
├── docker-compose.yml       postgres + backend + web 一键编排（可选自托管）
├── .env.example             部署配置模板
├── LICENSE                  GPL-3.0
└── README.md
```

## 想改名 / 换域名

- 名字 **StarBridge · 星桥** 是这次新起的，寓意「星点连成桥」。
- 改展示名需要动的地方：`frontend/index.html` 的 `<title>`、`frontend/src/components/BrandLogo.vue`、`frontend/src/assets/text.js`，以及页面内文案（`desktop/board.vue`、`desktop/footer.vue`、`mobile/footer.vue`、`desktop/button/login.vue`、`mobile/login.vue`、`mobile/navi.vue` 等；可在 `frontend/src` 全量搜索 `StarBridge` / `星桥`），再加上后端与前端 `package.json` 的项目名。`VITE_SITE_NAME` 对应 `siteConfig.name`，可用它统一修改部分展示名；换名时记得一并检查上述写死文案。更换品牌标时同步修改 `components/BrandMark.vue` 与 `assets/images/starbridge-mark.svg`。
- 域名不用改代码：部署时改 `.env` 的 `SITE_ADDRESS` 与 OAuth 回调地址即可。

## 许可证与致谢

- 本项目遵循 **GPL-3.0**，完整许可证见 [LICENSE](LICENSE)。
- 原始项目：[EachStar](https://github.com/FTLIKON/EachStar)（作者 FTLIKON 等，GPL-3.0）。感谢原作者打下的原型基础；本仓库是在其之上的独立衍生版本，与原站点 `each-star.com` 无隶属关系。
- 新品牌标与配套图标为本项目自绘矢量资产，仅作为本站视觉标识使用。