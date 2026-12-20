# NanoPeek

Windows 10 / 11 轻量原生空格快速预览工具（C++20 / Win32 / Direct2D / DirectComposition）。

在文件资源管理器或桌面选中文件，按下 **Space** 即可毫秒级弹出预览窗口；内置插件化架构，支持图片/动图/矢量图、音视频、PDF、代码/Markdown/超大日志、压缩包、字体与 SQLite 数据库预览。

## 界面预览

![NanoPeek 预览示例](docs/preview_image.jpg)
![资源占用](docs/resource_usage.jpg)

## 核心特性

- **原生轻量**：纯 C++20 + Win32 / Direct2D / DirectWrite / DirectComposition，无 Electron、无 WebView2 运行时依赖。
- **极低后台占用**：常驻托盘，隐藏预览窗 30 秒后自动修剪冷内存工作集（待机约 `< 2 MB`），再次按空格秒开。
- **零文件锁**：统一使用 `FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE` 打开并尽快释放句柄，预览期间可正常重命名、移动或删除原文件。
- **防误触焦点守卫**：通过 UI Automation 检测当前焦点，在地址栏、搜索框或 `F2` 重命名状态下按空格不会误触发预览。
- **目录联播与分类筛选**：支持方向键与标题栏 `< / >` 快速切换同目录文件，右上角可按 6 大分类（图片 / 视频 / 音频 / PDF / 文本 / 其他）即时筛选。
- **自适应窗口与日夜主题**：根据图片/视频/文档纵横比及屏幕横竖屏自动计算最佳窗口尺寸；按本地时间自动切换日间浅色毛玻璃（07:00–18:00）与夜间深色毛玻璃（18:00–07:00）。
- **大文件友好**：超大文本/日志采用滑动窗口按需读取（实测 200 MB+ 文件流畅滚动），压缩包支持全量条目解析与虚拟视口渲染。

## 支持的文件格式

| 分类 | 插件模块 | 支持扩展名 | 说明 |
| :--- | :--- | :--- | :--- |
| **图片 / 矢量 / RAW** | `preview_image.dll` | `.png` `.jpg` `.jpeg` `.bmp` `.gif` `.webp` `.ico` `.tif` `.tiff` `.svg` `.heic` `.heif` `.avif` `.cr2` `.nef` `.arw` `.dng` `.orf` `.rw2` `.pef` `.srw` `.raf` | EXIF 自动旋转、GIF 动图播放/暂停、SVG 矢量缩放、多分辨率 ICO 自动取最高清帧、滚轮缩放与拖拽平移（HEIC/AVIF/RAW 依赖系统对应 WIC 编解码器） |
| **视频** | `preview_media.dll` | `.mp4` `.mov` `.m4v` `.mkv` `.avi` `.wmv` `.webm` | Media Foundation + D3D11 硬件解码、进度条拖拽、单视频循环、倍速播放、悬浮音量调节 |
| **音频** | `preview_media.dll` | `.mp3` `.wav` `.m4a` `.aac` `.flac` `.wma` | 内嵌封面提取、动态频谱条、进度/循环/倍速/音量控制 |
| **PDF 文档** | `preview_pdf.dll` | `.pdf` | 基于 PDFium 高清矢量渲染、右侧可拖动滚动条、滚轮缩放与拖拽平移、划词选择与 `Ctrl+C` 复制（支持 UIA 划词取词） |
| **文本 / 代码 / Markdown / 表格** | `preview_text.dll` | `.txt` `.md` `.markdown` `.json` `.json5` `.jsonc` `.jsonl` `.xml` `.ini` `.cfg` `.conf` `.yaml` `.yml` `.toml` `.csv` `.tsv` `.log` `.env` `.gitignore` `.gitattributes` `.editorconfig` `.dockerfile` `.cpp` `.cxx` `.cc` `.c` `.h` `.hpp` `.hxx` `.py` `.pyw` `.js` `.ts` `.jsx` `.tsx` `.vue` `.svelte` `.css` `.html` `.htm` `.cmake` `.ps1` `.bat` `.cmd` `.sh` `.rs` `.go` `.java` `.kt` `.kts` `.swift` `.dart` `.cs` `.lua` `.rb` `.php` `.r` `.m` `.mm` `.sql` `.dox` `.sln` `.vcxproj` `.props` `.targets` `.gradle` `.proto` `.graphql` `.tf` `.hcl` `.nix` `.zig` `.v` `.sv` `.asm` `.s` | 语法高亮、Markdown 渲染/源码切换、CSV/TSV 表格/源码切换、超大文件滑动窗口、划词复制与 UIA 取词 |
| **压缩包** | `preview_archive.dll` | `.zip` `.7z` `.tar` `.tgz` `.gz` `.bz2` `.xz` `.txz` `.tbz2` `.rar` `.cab` `.iso` | ZIP/ZIP64 原生高速中央目录解析，其余格式调用系统 `tar.exe`；全量条目虚拟视口滚动 |
| **字体** | `preview_font.dll` | `.ttf` `.otf` `.ttc` | DirectWrite 多字号中英文样张与字体元数据预览 |
| **SQLite 数据库** | `preview_sqlite.dll` | `.db` `.sqlite` `.sqlite3` `.db3` | 只读内存反序列化加载（零锁）、左侧数据表列表、右侧虚拟网格浏览 |
| **文件夹与其他文件** | 内置宿主卡片 | 任意文件夹及未匹配扩展名 | 展示目录概览（文件数/子目录数/体积）或基础文件信息 |

## 常用快捷键

- `Space`：打开 / 关闭预览
- `Esc`：关闭预览
- `↑` / `↓` / `←` / `→`：切换同目录上一个 / 下一个文件
- `Ctrl + 滚轮`：缩放图片 / PDF / 文本字号
- `Ctrl + 0`：重置缩放比例
- `Ctrl + C` / `Ctrl + A`：复制 / 全选（PDF 与文本预览）

## 从源码编译

### 环境要求

- Windows 10 (1903+) 或 Windows 11 (x64)
- Visual Studio 2022（含「使用 C++ 的桌面开发」工作负载）或 MSVC Build Tools
- CMake 3.20+

### 编译命令

本仓库不包含第三方二进制或大型合并源码文件；首次执行 `cmake` 配置时会自动通过 `FetchContent` 下载 **PDFium** 与 **SQLite** 依赖：

```powershell
# 1. 克隆仓库
git clone https://github.com/<your-username>/NanoPeek.git
cd NanoPeek

# 2. 配置（首次会自动下载 PDFium 与 SQLite 依赖）
cmake -S . -B build -G "Visual Studio 17 2022" -A x64

# 3. 编译 Release 版本
cmake --build build --config Release --parallel
```

编译完成后，可执行文件与插件位于 `build/bin/Release/`：

```text
build/bin/Release/
├── NanoPeek.exe
└── plugins/
    ├── pdfium.dll
    ├── preview_archive.dll
    ├── preview_font.dll
    ├── preview_image.dll
    ├── preview_media.dll
    ├── preview_pdf.dll
    ├── preview_sqlite.dll
    └── preview_text.dll
```

#### 离线 / 自定义依赖路径（可选）

如果本地已准备好 PDFium 或 SQLite 目录，可在配置阶段通过参数指定，跳过自动下载：

```powershell
cmake -S . -B build -G "Visual Studio 17 2022" -A x64 `
  -DNANOPEEK_PDFIUM_DIR="C:/path/to/pdfium" `
  -DNANOPEEK_SQLITE_DIR="C:/path/to/sqlite"
```

## 开源组件说明

本项目使用了以下开源软件，详细许可说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)：

- **[PDFium](https://pdfium.googlesource.com/pdfium/)**（预编译包来自 [bblanchon/pdfium-binaries](https://github.com/bblanchon/pdfium-binaries)）— BSD 3-Clause / Apache-2.0 / MIT，用于 PDF 渲染与文本提取。
- **[SQLite](https://www.sqlite.org/)** — Public Domain，用于只读 SQLite 数据库表预览。

## 开源协议

本项目基于 [MIT License](LICENSE) 开源。
