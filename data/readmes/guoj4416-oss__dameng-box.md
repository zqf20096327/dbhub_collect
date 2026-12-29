# 大梦软件盒 (DamengBox)

你的私人 **iOS 离线工具与横屏游戏盒子**。只占 **1 个免费 Apple ID 名额**，以后添加新工具或新游戏**无需重新编译、无需重装 App、无需购买 `.p12` 证书**。

## 内置功能

1. **导入 `.zip` 小程序 / 小游戏**：点右上角 `+`，直接导入包含 `index.html` 与可选 `manifest.json` 的 `.zip` 包。
2. **原生横竖屏切换 + 全屏沉浸**：在 `manifest.json` 中设置 `"orientation": "landscape"` 即可让游戏自动旋转至横屏全屏，退出时自动恢复竖屏。
3. **平台级通用网络加速（v1.3.0+，所有小程序自动生效）**：连接复用与 HTTP 缓存、常见平台智能 `Referer/UA`、HEAD 探测 + `Range` 分片并发下载、下载结果本地缓存、按小程序 ID 的 WKWebView 热复用。
4. **内置原生桥接 (`window.DamengBox`)**：
   - `downloadFile(url | { url, headers, referer, userAgent })` — 通用下载并落盘，返回 `file://` 路径
   - `onDownloadProgress(cb)` / `clearCache()` — 下载进度与缓存清理
   - `saveVideoToPhotos(url | { url | filePath, headers, referer, userAgent })` — 下载或本地直写系统相册
   - `saveImageToPhotos(src | { source, headers })` — 保存网络图片或 Base64 图片到相册
   - `getClipboard()` / `copyText(text)` — 读写系统剪贴板
   - `httpRequest({ url, method, headers, body, responseType, cacheTTL })` — 原生请求（绕开网页 CORS 限制）
   - `setOrientation("landscape" | "portrait" | "auto")` — 动态切换方向
   - `setCloseButtonVisible(bool)` / `toast(message)` / `close()` — 悬浮按钮、轻提示与返回首页
   - `openInSafari(url)` — 应用内全屏 Safari 打开 http/https（共享 Safari Cookie/登录态，Done 返回），resolve `{opened:true}`（v1.7.0+）
   - `openExternal(url)` — 调起系统默认浏览器打开 http/https，resolve `{opened:true}`（v1.7.0+）
   - `getDeviceInfo()` / `supports(name)` — 设备信息与能力检测
5. **内置 2 个示例**：
   - `🎬 视频去水印`（支持剪贴板自动读取、视频预览、原生保存到相册）
   - `🎮 横屏闪避`（横屏全屏 60fps Canvas 游戏）
6. **大梦商店 / 在线更新（v1.5.0+）**：首页右上角购物袋图标进入商店，填入网站 `catalog.json` 地址即可：
   - 「可安装」一键安装未装的小程序；「可更新」按 `id` + 版本号（优先 `versionCode`）提示更新，一键更新或全部更新；
   - 更新覆盖同 ID 目录、保留本地数据；首页有更新时显示蓝字提示与红色角标；删除仍在首页「管理」里操作。
   - 目录格式与网站搭建见 [STORE_WEBSITE_AI_PROMPT.md](STORE_WEBSITE_AI_PROMPT.md)。
7. **设置 / 本地备份 / 原生 storage / 桌面快捷方式（v1.6.0+）**：
   - 首页左上角齿轮进「设置」：三指返回开关；备份文件夹（系统文件夹选择器，可选 iCloud 云盘/文件 App 中的文件夹）；自动备份间隔（关闭/每天/每2天/每3天）；立即备份（仅数据/完整）、备份列表恢复、从文件导入恢复；最多保留最近 5 份。
   - 备份内容：已装小程序文件（完整模式，排除 `.cache`）、原生 storage（`Documents/MiniAppData/<id>/storage.json`）、各小程序 `localStorage` 快照、盒子设置。换签名/卸载前请备份并确认备份文件夹在 iCloud/文件中；重装后重选文件夹即可恢复。
   - 原生存储 API：`window.DamengBox.storage.get/set/remove/keys/clear`（`supports('storage')` 检测），每小程序独立、随备份打包、不占 5MB `localStorage` 配额。
   - 桌面图标：外壳支持 `damengbox://open?id=<小程序id>`，长按首页小程序 →「添加到主屏幕（快捷指令）」按提示用系统「快捷指令」添加到主屏幕。
   - 开发者文档见 [MINIAPP_DEV_GUIDE.md](MINIAPP_DEV_GUIDE.md) 第 9/10 节。

## `manifest.json` 模板

```json
{
  "id": "my-game",
  "name": "我的横屏游戏",
  "icon": "🎮",
  "version": "1.0.0",
  "orientation": "landscape",
  "fullscreen": true,
  "category": "游戏",
  "entry": "index.html",
  "description": "一句话简介"
}
```

> v1.4.0+ 可选 `iconFile`（如 `"icon.png"`，包内 png/jpg/webp 图片，优先于 Emoji `icon` 显示）与 `defaultHeaders`（小程序级默认请求头）。

## 编译方式

- **云端（主路径）**：推送到 `main` 后由 GitHub Actions `Build DamengBox IPA`（`macos-15`）编译，Artifacts 下载 `DamengBox-unsigned-ipa`。Windows 下可直接用 GitHub REST API 提交并轮询编译结果。
- **本地 Windows（备选，免排队）**：`Package.swift` + `xtool.yml` 已就绪，按 [XTTOOL_BUILD.md](XTTOOL_BUILD.md) 在 WSL 里用 xtool 编出 `DamengBox.app` 并打成未签名 IPA。

> 两种方式都必须保持 **Bundle ID `com.dameng.box`**；安装/更新一律用 Sideloadly 同一 Apple ID 覆盖安装（不要卸载旧版），数据才会保留。

