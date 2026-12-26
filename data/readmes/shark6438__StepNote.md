<div align="center">

# StepNote · 步骤贴

**粘贴一段教程，自动拆成可勾选的步骤。**

把 AI 回复或操作清单贴进 Windows 浮窗，跟着做、逐项勾选，做了一半也能回来接着做。

[![CI](https://github.com/shark6438/StepNote/actions/workflows/ci.yml/badge.svg)](https://github.com/shark6438/StepNote/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[**下载 Windows 安装版**](https://github.com/shark6438/StepNote/releases/latest/download/StepNote-Setup.exe) · [便携版](https://github.com/shark6438/StepNote/releases/latest/download/StepNote.exe) · [使用手册](docs/guide.md) · [English](README.en.md) · [反馈问题](https://github.com/shark6438/StepNote/issues)

</div>

![约 19 秒的 StepNote 使用动图，从粘贴教程到勾选、翻步和重新运行模板](docs/assets/tour.gif)

## 一次粘贴，整篇教程就能逐步执行

按 <kbd>Alt</kbd> + <kbd>Q</kbd> 呼出浮窗，在「步骤」模式下按 <kbd>Ctrl</kbd> + <kbd>V</kbd> 粘贴。StepNote 用本地规则识别编号、步骤标题和项目符号。每一步有独立的勾选框，说明、代码和截图跟着正文显示。翻到后面预览时，已完成的数量保持原样。

![自动分步实机演示，同一段编号说明从原文变成三个独立的勾选步骤](docs/assets/auto-split.png)

<details>
<summary>复制一段示例，试试自动分步</summary>

```text
1. 打开销售明细表
   确认日期和金额列。
2. 筛选本月数据
   检查首尾日期，排除跨月记录。
3. 导出工作簿
   另存为新文件，保留原始数据。
```

</details>

### 识别没拆对，怎么修？

例如，三个操作全挤在同一行，可能只得到一个勾选框。

```text
打开销售明细表；筛选本月数据；另存为新工作簿。
```

1. 点左上角「段落」，保留全文编辑。
2. 在每个动作前换行并加上 `1.`、`2.`、`3.`。
3. 切回「步骤」，检查是否出现三个勾选框。

![从一个勾选框到三个的实机示例，中间用段落模式补上换行和编号](docs/assets/split-repair.png)

如果某行说明也该是一个步骤，鼠标移到该行，点右侧行菜单里的「标记为步骤」。多拆了一行时，用同一个菜单选择「取消步骤标记 / 并入上一段」。

## 浮窗盖着按钮，也能点到底下

StepNote 置顶时可能刚好挡住「导出」。按 <kbd>Alt</kbd> + <kbd>W</kbd> 开启鼠标穿透，浮窗变淡，说明仍然可见。此时点击同一个位置，**命中的是下方应用的按钮**。再按一次就能继续编辑或勾选步骤。

穿透期间窗口不能拖动，需要挪位置时先按一次 <kbd>Alt</kbd> + <kbd>W</kbd> 恢复操作。

下图在示例导出窗口中对同一位置点了两次。右侧底部的「已导出」状态来自下方窗口收到点击后的反馈。

![实机对照，鼠标穿透关闭时浮窗挡住导出按钮，开启后浮窗留在原位，点击命中下方的导出按钮](docs/assets/pass-through.png)

## 和桌面便笺放在一起看

Windows 便笺适合零散记录，Tinta 擅长阅读 Markdown，PinNotes 可以把带待办的便笺留在桌面最前。StepNote 把**粘贴普通说明并自动分步**和**穿透到下方应用**放进同一个工作流程。

| 应用 | 主要用途 | 窗口置顶 | 粘贴普通说明后自动分步 | 鼠标穿透到下方应用 | 粘贴前要做的准备 | 数据位置 |
| --- | --- | --- | --- | --- | --- | --- |
| **StepNote** | 把教程变成可执行、可恢复的步骤 | 支持 | 支持编号、步骤标题、项目符号 | 支持，默认 `Alt` + `W` 切换 | 直接粘贴 | 本地 SQLite，无需账号 |
| [Microsoft Sticky Notes](https://support.microsoft.com/en-us/windows/apps/stickynotes/get-started-with-sticky-notes) | 快速记录、图片和账户同步 | 独立应用不支持 | 不支持，需手写 `- ` 清单 | 不支持 | 手动整理成清单 | 默认同步到微软账户 |
| [Tinta](https://github.com/oipoistar/tinta) | Markdown / Mermaid 阅读与编辑，可勾选 Markdown 任务项 | 支持，[见更新日志](https://github.com/oipoistar/tinta/blob/master/CHANGELOG.md) | 不支持，需手写 `- [ ]` 任务项 | 不支持 | 先存成文件，手动加任务项 | 本地文件 |
| [PinNotes](https://github.com/AleenaTahir1/Pin-Notes) | 置顶便笺、Markdown 待办、Obsidian 同步 | 支持 | 不支持，需手写清单 | 不支持 | 手动整理成清单 | 本地文件或 Obsidian 同步 |

> 对比依据为各项目的公开资料。表中「不支持」指该项目没有提供这项操作方式，需要由使用者手动完成。

### 什么时候不必用 StepNote

- 只是随手记几行，或者需要在手机上看一眼，Windows 便笺更省事。
- 已经有一份整理好的 Markdown 文档，只想安静地读，各种 Markdown 阅读器都比它专注。
- 只想把一份待办钉在桌面角落，置顶便笺类工具足够。

StepNote 盯着的是另一种情况：手上有一段还没整理的长说明，下面的软件正等着你操作。

> Windows 便笺一行指独立的 Microsoft Sticky Notes 应用。[OneNote 的新版便笺](https://techcommunity.microsoft.com/blog/microsoft_365blog/onenote%E2%80%99s-new-sticky-notes-feature-for-windows-receives-update/4240339) 支持把弹出便笺置顶。

## 还有哪些功能？

- **Markdown 与代码**。代码块支持语言标记、语法高亮和整块复制。[查看界面](docs/assets/code.png)
- **子步骤**。带缩进的编号或项目符号会保留为一层子步骤；主步骤显示子步骤进度，双击或点箭头进入子步骤列表，Tab / Shift + Tab 调整层级。
- **极简模式与贴边**。只看当前一步，或者暂时把浮窗收到屏幕边缘；点击标签收起、展开，按住标签可拖回工作区。
- **模板与备忘录**。收藏常做的流程，每次执行保留独立进度。临时文字和截图可以存进备忘录。[查看目录](docs/assets/memos.png)
- **开机自启与更新**。右键托盘图标勾选「开机自动启动」，登录后静默驻留托盘，无需管理员权限；「检查更新…」会查询 GitHub 最新版本并打开下载页。

## 下载与快捷键

支持 **Windows 10 / 11 x64**，已包含 .NET 运行环境，当前版本未做数字签名。

- **安装版**（推荐）：下载 `StepNote-Setup.exe` 运行，按当前用户安装，无需管理员权限；自动创建开始菜单快捷方式，可选桌面快捷方式，可在 Windows「设置 → 应用」中卸载。卸载器会移除程序、快捷方式和仍指向本程序的登录启动项，但保留本机数据。
- **便携版**：下载单个 `StepNote.exe`，放到常用目录后双击启动，不写入卸载信息。

所有发布文件都附带 `SHA256SUMS.txt`。安装版和便携版共用同一份本机数据，切换版本不会丢失笔记。[全部版本](https://github.com/shark6438/StepNote/releases/latest)

| 按键 | 动作 |
| --- | --- |
| `Alt + Q` | 显示或隐藏浮窗 |
| `Alt + W` | 开关鼠标穿透 |
| `Ctrl + V` | 粘贴说明或截图 |
| `Ctrl + N` / `Ctrl + M` | 新建步骤 / 备忘录 |
| `Ctrl + O` | 打开目录 |
| `Ctrl + Enter` | 在光标处分步或分段 |

全局按键有冲突时，可以在托盘菜单中的「快捷键设置」改键。双击托盘图标会显示浮窗并退出鼠标穿透。托盘菜单还包含「开机自动启动」「打开登录启动目录」和「检查更新…」。

## 本地保存与开发

进度、模板、备忘录和图片保存在 `%LOCALAPPDATA%\StepNote\StepNote.db`。只有主动粘贴时才读取剪贴板，应用无需账号或 AI 密钥。数据库没有额外加密，备份时请先退出程序，再复制整个数据目录。

项目分为 `App`、`Core`、`Data`、`Platform`、`Services`、`UI` 和 `Verify` 七层，功能扩展方式见[架构说明](docs/architecture.md)。提交前请阅读[贡献指南](CONTRIBUTING.md)与[行为准则](CODE_OF_CONDUCT.md)。

[详细使用说明](docs/guide.md) · [从源码构建](docs/build.md) · [版本记录](CHANGELOG.md) · [第三方组件](third-party/README.md) · [MIT 许可证](LICENSE)
