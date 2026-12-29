# Volmica

**Windows 磁盘空间管理工具**　·　原名 Windows 空间管理器

把散落在多块硬盘里的应用、游戏和文件归拢到一张空间地图里。方块面积对应占用大小，跨盘分布也能直接看清——比如微信本体在 C 盘、聊天记录在 D 盘，或者游戏装在好几块盘上时，哪一项最吃空间不用再一层层翻文件夹。

### 核心视图

- **分类与一屏总览**：既能进具体分类逐项查，也能切到「一屏总览」把同类项目放在一起比（演示场景下可同时对比 28 个应用或 17 款游戏，如《地平线 5》与《博德之门 3》合计超 300 GB）。
- **单盘切换**：点一下盘符就能看某块盘的剩余容量与占用结构（如演示中的 D 盘剩余 40 GB）。

### 玻璃主题与自定义

支持浅色和深色模式下的独立壁纸。进入 **个性化 → 壁纸设置 → 自定义** 选本机图片后，可单独调节背景模糊、磨砂强度和玻璃透明度；在深色夜景底图下，数值与层级依然保持可读。

> **演示说明**　截图和视频均来自玻璃主题的实际窗口。浅色与深色模式都能自选壁纸，切换模式沿用最近应用的同一张图。壁纸不随程序分发。应用和游戏使用真实标识，磁盘、占用与使用记录均为示例。界面按 GiB 显示，D 盘剩余约 40.5 GiB。[数据与图标来源](Docs/预览说明.md)

> **程序未进行数字签名。目前仅在 Windows 10 22H2 x64（19045）验证，Windows 11 尚未验证。** 需要 .NET Framework 4.8。请核对发布页的 SHA-256。
>
> [源码公开，限非商业使用](LICENSE.txt)　·　PolyForm Noncommercial 1.0.0

**[Volmica 1.3.0 RC 3](https://github.com/Yhmx6/Volmica/releases/tag/v1.3.0-rc.3) · x64 预发布版**　[稳定版 1.2.0](https://github.com/Yhmx6/Volmica/releases/tag/v1.2.0)

[便携版 ZIP](https://github.com/Yhmx6/Volmica/releases/download/v1.3.0-rc.3/Volmica-1.3.0-rc.3-win-x64-portable.zip)　·　[安装包 EXE](https://github.com/Yhmx6/Volmica/releases/download/v1.3.0-rc.3/Volmica-1.3.0-rc.3-win-x64-setup.exe)　·　[SHA-256 校验文件](https://github.com/Yhmx6/Volmica/releases/download/v1.3.0-rc.3/SHA256SUMS.txt)

本次改进启动、旧索引搜索和扫描取消，修复异常任务与应用偏好影响正常记录的问题。程序和安装包未签名，实际安装与 Windows 11 待验证。[验证详情](Docs/验证范围.md) · [备份和回退](Docs/使用指南.md#数据与回退)

[**13 秒动效与切页对照**](https://yhmx6.github.io/Volmica/motion.html)　·　[**观看 84 秒功能演示**](https://yhmx6.github.io/Volmica/)　·　[原版 34 秒](https://yhmx6.github.io/Volmica/#short)　·　[实拍图册](https://yhmx6.github.io/Volmica/#overview)　·　[性能对照](https://yhmx6.github.io/Volmica/性能对照.html)　·　[正式版 v1.2.0](https://github.com/Yhmx6/Volmica/releases/tag/v1.2.0)

[![浅色玻璃主题下的全部磁盘总览](Docs/images/p18-overview.webp)](https://yhmx6.github.io/Volmica/#overview)

### 实拍对照

| 正常浏览 | 一屏总览 |
| --- | --- |
| [![应用正常浏览](Docs/images/p18-apps.webp)](https://yhmx6.github.io/Volmica/#apps) | [![28 个应用一屏总览](Docs/images/p18-apps-all.webp)](https://yhmx6.github.io/Volmica/#apps-all) |
| [![游戏正常浏览](Docs/images/p18-games.webp)](https://yhmx6.github.io/Volmica/#games) | [![17 款游戏一屏总览](Docs/images/p18-games-all.webp)](https://yhmx6.github.io/Volmica/#games-all) |

[应用管理](https://yhmx6.github.io/Volmica/#library)　·　[使用统计](https://yhmx6.github.io/Volmica/#stats)　·　[下载完整版](https://github.com/Yhmx6/Volmica/releases/download/v1.2.0-ui.preview.18/glass-features.mp4)　·　[下载原版短片](https://github.com/Yhmx6/Volmica/releases/download/v1.2.0-ui.preview.18/glass-demo.mp4)　·　[下载 14 张窗口实拍](https://github.com/Yhmx6/Volmica/releases/download/v1.2.0-ui.preview.18/glass-screenshots.zip)

### 换上自己的壁纸

[![浅色玻璃主题的壁纸设置，选择本机图片并调整透明度](Docs/images/p18-light-custom.webp)](https://yhmx6.github.io/Volmica/#light-custom)

查看同一张空间地图在三张自选背景下的效果　[星河](https://yhmx6.github.io/Volmica/#stars-ready)　·　[时钟阁楼](https://yhmx6.github.io/Volmica/#clocks-ready)　·　[暮色窗景](https://yhmx6.github.io/Volmica/#city-ready)。

### 切页与方块配色（预览 20 实测）

工作区会保留列表筛选、选中项和滚动位置。切盘支持中途折返，设置中可关闭动效。玻璃主题下，方块不透明度和色彩浓度都调到 100% 后，分类显示独立实色，应用方块使用图标主色。

在隔离窗口站中，81 次返回已访问页的首帧中位数由预览 19 的 29.43 毫秒降到 2.57 毫秒。首次展开应用分类仍需约 144 毫秒。这里测量的是 WPF 绘制回调。[查看动效样例、测试方法和原始数据](https://yhmx6.github.io/Volmica/motion.html)

### 扫描和运行性能（预览 18）

与预览 17 在同一台电脑上对照，五种自建 NTFS 测试目录的全流程耗时中位数下降 22.6% 至 30.1%。100 万条模拟记录建索引从 40.28 秒缩短到 19.63 秒。该项未计入真实整盘枚举，不能据此估算整盘扫描时间。

大目录新增文件时的累计 CPU 时间增加了 8.3%，刚建库后首次读取摘要与小快照首次保存也有额外开销。[逐轮读数](https://yhmx6.github.io/Volmica/性能对照.html)　·　[方法与边界](Docs/扫描性能与回归验证.md)

### RC 3 更新内容

- **启动和搜索**　减少总览首次打开时的重复工作，加快旧索引的文件名搜索。加速旧索引仍由你主动选择。
- **取消和退出**　等待数据库写入时可以取消扫描。关闭期间保留待复查目录，搜索取消后丢弃尚未交付的旧结果。
- **资料恢复**　损坏的任务记录单独标记。偏好归属无法确定时，程序会暂停读取使用历史，保留正常应用的标签和原始数据。
- **更新安装**　识别已核对的 RC 1 与公开 RC 2 安装内容，保留已有快捷方式选择。文件不匹配或上次事务未完成时停止跨版更新。

[从源码构建 RC 3](Docs/候选验收.md) · [诊断日志](Docs/使用指南.md#导出诊断日志) · [安装与修复](Docs/使用指南.md#rc-3-的桌面快捷方式) · [上一版 RC 2](https://github.com/Yhmx6/Volmica/releases/tag/v1.3.0-rc.2)

### 试用 Volmica 1.3.0 RC 3

从预览 21 起，主程序更名为 `Volmica.exe`。原有的资料库路径、索引身份和单实例机制保持兼容。演示视频与性能数据沿用更名前的版本。

建议先试便携版。程序和安装包均未签名，需要 .NET Framework 4.8。仅在 Windows 10 22H2 x64（19045）进行隔离验证。Windows 11 和真实安装、升级、卸载尚未实测。程序内版本为 `1.3.0-rc.3`，更新前请从托盘退出旧版并备份完整资料目录。

1. 下载[便携版](https://github.com/Yhmx6/Volmica/releases/download/v1.3.0-rc.3/Volmica-1.3.0-rc.3-win-x64-portable.zip)，核对 [SHA-256](https://github.com/Yhmx6/Volmica/releases/download/v1.3.0-rc.3/SHA256SUMS.txt)，完整解压到新的可写目录，保留 `portable.mode`。
2. 从托盘退出旧版，运行 `Volmica.exe`。便携版在程序旁的 `Data` 保存数据。请保留原目录及数据备份。
3. 选择本机 NTFS 磁盘后开始扫描。F5 更新，F1 打开离线使用说明。点左上角「…」进入个性化和设置。
4. 右击具体项目可移入隐私空间，仅在当前资料库中隐藏。原文件仍在原位，未加密。可在设置中移出。

本机索引和图标识别不需要模型。可选的模型服务默认关闭，发送摘要前会显示预览并要求确认。请勿在公开问题中附上个人数据库、密钥或未脱敏路径。

[从源码构建](Docs/开发说明.md)　·　[版本记录](CHANGELOG.md)　·　[测试与边界](Docs/验证范围.md)　·　[第三方组件](ThirdParty/关于第三方组件.txt)

### 使用许可

Volmica 的项目代码采用 [PolyForm Noncommercial License 1.0.0](LICENSE.txt)。在许可允许的非商业用途下，可以使用、修改和分发。商业使用须另获授权。分发时应附许可全文或[许可原文网址](https://polyformproject.org/licenses/noncommercial/1.0.0)，并保留许可要求的必要声明。具体条件以许可原文为准。

本项目公开源码，许可限制商业用途。第三方组件遵循[各自的许可](ThirdParty/关于第三方组件.txt)。演示中的应用商标、图标及自选壁纸等素材归各自权利人所有。
