# LiMe

[![docker](https://github.com/Anboyyt/LiMe/actions/workflows/docker.yml/badge.svg)](https://github.com/Anboyyt/LiMe/actions/workflows/docker.yml)
[![GitHub Release](https://img.shields.io/github/v/release/Anboyyt/LiMe?sort=semver)](https://github.com/Anboyyt/LiMe/releases)
[![Docker Pulls](https://img.shields.io/docker/pulls/lixxh/lime)](https://hub.docker.com/r/lixxh/lime)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Telegram Channel](https://img.shields.io/badge/Telegram-Channel-26A5E4?logo=telegram&logoColor=white)](https://t.me/Lime_see)
[![Telegram Chat](https://img.shields.io/badge/Telegram-Chat-229ED9?logo=telegram&logoColor=white)](https://t.me/Lime_seee)

**轻量 Jellyfin 兼容媒体服务器 · 只适配 PanSave**

兼容 Jellyfin 客户端、爆米花、SenPlayer、VidHub —— **SenPlayer 体验最佳**。

最新版本 **v1.23.38** · [更新记录](#更新记录) · [Docker Hub](https://hub.docker.com/r/lixxh/lime)

服务端代客户端跟一跳 PanSave 的 302；**外网直接访问 LiMe 就能播放**，
视频流不再绕经 PanSave 反向代理。

```
客户端 → LiMe → 302 → 115/123 CDN → 播放
```

默认自动开启：LiMe 在服务端把 PanSave 那一跳跟掉，直接把最终 CDN 地址交给客户端
—— PanSave 的 16868 端口完全不用暴露到公网。PanSave 慢或连不上时会自动回退原 302，
不会把起播卡死。

> 服务端不接触视频字节、不转码、不缓存 URL。播放大库时 LiMe 几乎不占上传带宽。

---

## 目录

- [为什么是 LiMe](#为什么是-lime)
- [功能特性](#功能特性)
- [快速开始](#快速开始)
- [客户端兼容](#客户端兼容)
- [Web 界面](#web-界面)
- [片头片尾](#片头片尾)
- [媒体库管理](#媒体库管理)
- [运维面板](#运维面板)
- [访问控制](#访问控制)
- [本地播放器唤起](#本地播放器唤起)
- [配置项](#配置项)
- [播放链路](#播放链路)
- [刮削](#刮削)
- [本地元数据](#本地元数据-nfo--本地图片)
- [外挂字幕](#外挂字幕)
- [多版本合并](#多版本合并)
- [搜索](#搜索)
- [部署模式](#部署模式)
- [更新记录](#更新记录)
- [已实现接口](#已实现接口)
- [本地开发](#本地开发)
- [目录结构](#目录结构)
- [社区与许可证](#社区与许可证)

---

## 为什么是 LiMe

- **只为「网盘 STRM + 302」这一件事**。不接云盘 API、不做转码、不缓存直链，
  云盘那层全部交给 PanSave，LiMe 只负责索引和协议。
- **29 万条 STRM 能扫**。流式 `WalkDir` + 12 个解析 worker + 批量事务，
  实测 29 万条约 2 秒完成启动对账，扫描内存不随文件数线性增长。
- **出网带宽几乎为零**。播放时只回一个 302，视频字节从 CDN 直进客户端，
  NAS 不承担中转。
- **复用官方客户端生态**。实现 Jellyfin 兼容 API，Android / Android TV /
  Infuse / VidHub / SenPlayer / 爆米花都能直接连。
- **单二进制 + SQLite**。Go 静态编译，无 CGO、无外部数据库、无前端构建链。

## 功能特性

| 能力 | 说明 |
|---|---|
| Jellyfin / Emby 兼容 | 同时接受 `/emby/...` 前缀，PanSave 的 Emby 配置校验可直接通过 |
| 302 直连 | 服务端只发重定向，不碰视频字节；默认 auto 在服务端跟掉 PanSave 一跳，失败/超时回退原 302 |
| 多人同播 | 同一视频第二个设备由 PanSave 分配 115 网盘副本，避开同一直链并发 403；自动识别反代入口，也可在面板手动指定 |
| 播放设置面板 | 跟跳模式、DirectStreamUrl、播放鉴权、多人同播全部在 `/web/` 里调，保存即时生效，不用改 compose |
| 片源优先 | 按分辨率 / HDR / DV / 编码等偏好重排片源，支持全局默认与用户单独覆盖；客户端指定片源 ID 时仍以指定为准 |
| 片源名称 | 版本列表显示平台和发布组；片源名称可选完整 / 标准 / 紧凑 / 极简格式，也可自定义字段与顺序，保存即时生效 |
| 媒体信息 | 详情页展示视频 / 音频 / 字幕轨道信息（编码、分辨率、帧率、码率、HDR、位深、语言、声道等），多片源可切换 |
| 健康检查 | `/health` 进程级；`/health/deep` 带数据库探测、uptime、goroutine 和内存快照，供容器 healthcheck 使用 |
| 下载 / 离线缓存 | 客户端通过 `/Items/{id}/Download`、`/Items/{id}/File` 下载原片；默认 302 到 CDN，不占 NAS 带宽，`proxy` 模式可兜底不跟 302 的下载器 |
| STRM 索引 | 扫描 `.strm`，自动识别电影 / 剧集 / 季 / 单集，支持多版本归并 |
| 多盘 / 多路径 | 一个媒体库可包含多个文件夹；面板直接列出容器内已挂载的目录，下拉选中即可添加，不用手写路径 |
| TMDB 刮削 | 按目录里的 `{tmdb-ID}` 精确刮削，海报 / 背景 / Logo / 简介 / 演员 |
| 手动识别 | 详情页按标题搜索 TMDB，选中结果即可改绑并重新刮削；目录名缺 `{tmdb-ID}` 也能救回来 |
| 图片尺寸 | 海报可选 w342 / w500 / w780 / original，剧照可选 w92 / w185 / w300 / original；单集封面可继承剧集海报，也可单独下载剧照 |
| 待处理 | 没 TMDB ID、刮削失败、缺图、重复条目集中展示；支持单条重试、一键重试全部失败条目、一键补齐缺图；重复条目只提示不自动合并 |
| 运维维护 | 图片孤儿清理、扫描/刮削/备份任务历史、卡顿阈值面板可调、运行诊断；支持从库中移除单条（只删数据库，不动 STRM / 网盘） |
| 本地元数据 | 识别同目录 `.nfo` 与 `poster.jpg` / `fanart.jpg`，本地优先；实时监控补读后到的 NFO / 海报，剧集根目录 `tvshow.nfo` 与图片写入剧集 |
| 实时监控 | 新 `.strm` 落盘即增量解析并精准刮削，删除/改名同步清理；最后一个片源删除后播放记录保留一年，同文件重新入库自动迁回 |
| 片头片尾 | 章节 + 音频指纹两种来源，返回 `MediaSegments`，支持手动标记 |
| 入库通知 | 刮削完成后推送 Telegram，同剧同季多集合并，电影逐部通知；可选独立 Bot |
| 多用户 | 独立进度、收藏、已看状态；按库授权、并发上限、播放/下载开关、设备管理与一键下线 |
| 访问控制 | 按国家/省份白名单或黑名单放行，支持 IP/CIDR 清单、内网与管理员放行 |
| 相似推荐 | 按类型 / 演员 / 评分 / 年份打分，电影只推电影、剧集只推剧集 |
| 本地播放器 | 唤起 PotPlayer / VLC / MPV / IINA / Infuse，也可导出 m3u |
| 自带 Web UI | `/` 原生媒体界面，`/web/` 运维面板，均无前端框架 |
| 单二进制 | Go 静态编译 + SQLite，镜像约 150MB（含 ffmpeg） |

---

## 快速开始

预构建镜像由 GitHub Actions 发布，支持 `linux/amd64` 和 `linux/arm64`。

### 方式一：Docker Compose（推荐）

新建 `docker-compose.yml`，粘贴下面这段，只改密码和 `volumes` 里的 STRM 路径：

```yaml
services:
  li

[...截断...]

me:
    image: lixxh/lime:latest
    container_name: lime
    restart: unless-stopped
    ports:
      - "886:886"
    environment:
      TZ: Asia/Shanghai
      LIME_ADMIN_USER: "Lime"
      LIME_ADMIN_PASSWORD: "change-me"
    volumes:
      - ./data:/data
      - /path/to/your/strm:/strm:ro    # ← 你的 PanSave STRM 目录
```

> **首次登录**：账号 `Lime`，密码 `change-me`。这个密码是公开的默认值，
> 登录后请立即在 `/web/` 面板里修改；仍在用默认密码时，首页和面板都会提示。
> 默认账号只在数据库还没有用户时创建，升级已有部署不会改动现有账号。

媒体目录挂到容器内 `/strm` 即可，LiMe 会按 `/strm` 下的一级子目录
（电影 / 剧集 / 动漫 …）自动建库并推断类型，不需要写
`LIME_LIBRARIES` 或 `LIME_LIBRARY_ROOTS`。

> 多个媒体目录：每块盘挂到自己的顶层路径，名字随意（`/资料库`、`/动画库`…），
> **不要挂到只读的 `/strm` 子目录下**——Docker 无法在只读挂载里创建挂载点，
> 容器会直接启动失败（`read-only file system`）。
> 自动探测只认 `/strm`、`/media`；自定义挂载点启动后在 `/web/` 的媒体库管理里
> 直接添加即可，目录选择器可以一直退到根目录，也能手动输入路径。想零配置建库，
> 再写 `LIME_LIBRARIES: "媒体库|/strm,/资料库,/动画库|mixed"`。
> 一个库可以挂多个互不包含的目录。

```bash
docker compose up -d
```

也可以直接下载模板：

```bash
curl -fsSLO https://raw.githubusercontent.com/Anboyyt/LiMe/main/docker-compose.standard.yml
mv docker-compose.standard.yml docker-compose.yml
```

### 方式二：docker run

```bash
docker run -d --name lime \
  --restart unless-stopped \
  -p 886:886 \
  -v /path/to/data:/data \
  -v /path/to/strm:/strm:ro \
  -e LIME_ADMIN_USER=Lime \
  -e LIME_ADMIN_PASSWORD=change-me \
  lixxh/lime:latest
```

### 方式三：从源码构建

```bash
git clone https://github.com/Anboyyt/LiMe.git
cd LiMe
LIME_VERSION=$(git describe --tags --always --dirty) \
  docker compose -f docker-compose.yml -f docker-compose.build.yml up -d --build
```

本地构建必须显式传 `LIME_VERSION`（不传会报错），产物标签是
`lixxh/lime:local`，不会覆盖 `latest`；正式镜像由 CI 发布。

打开 `http://<服务器IP>:886` 就是媒体界面，用首次启动自动创建的账号登录；
运维面板在 `http://<服务器IP>:886/web/`。

> 首次启动会自动扫描建好的媒体库。扫描大库时建议设置
> `LIME_SCAN_ON_START=false`，启动后在面板里手动触发。

## 客户端兼容

| 客户端 | 状态 | 说明 |
|---|---|---|
| **SenPlayer** | ✅ 最佳 | 实际按它的请求行为做过针对性适配，片源切换 / 续播 / 字幕最完整 |
| VidHub | ✅ | 多版本列表、进度上报正常 |
| 爆米花（Filmly） | ✅ | 登录 / 浏览 / 播放正常 |
| Infuse | ✅ | 兼容性好，可作对照组 |
| Jellyfin 官方 Android / Android TV | ⚠️ 基础可用 | 浏览 / 播放 / 续播正常；服务端报 12.0.0，片头跳过按钮可显示 |
| Flow（Android TV） | ✅ | 0.10.4 起最低要求 Jellyfin 12.0.0；服务端报 12.0.0 后可正常连接 |
| jellyfin-web | ❌ | 浏览器播不了 mkv / H.265，服务端不转码，属架构固有边界 |

已针对性补齐的兼容点：

- API 路径首段大小写不敏感：`/emby/videos/{id}/stream.mkv` 与 `/Videos/...` 等价
- `/Items/Counts`、`/Items/Filters`、`/Items/{id}/Similar`、`/Studios`
- 演员：`/Persons`、`/Persons/{name|id}`、`/Items?PersonIds=` 反查；
  `/Items/{personId}` 也能返回 Person 条目，点演员可直接跳详情
- Emby 别名 `/People`、`/People/{name|id}`；搜索联想 `/Search/Hints`（含人物 hint），
  `/Items?IncludeItemTypes=Person` 返回演员列表
- 演员搜索兜底（面板「搜索」，默认开）：搜索词精确等于演员名时，把该演员的作品一并返回，
  给爆米花 / Infuse 这类没有人物搜索入口的客户端用；觉得重复可以关掉
- 「移除观看记录」：`POST|DELETE /Users/{id}/Items/{itemId}/HideFromResume`，
  SenPlayer / VidHub / Hills / Filmly / Yamby 可用；只隐藏，不清进度，重新播放自动恢复
- `/MediaSegments/{id}`、`/Items/{id}/ThemeMedia|ThemeSongs|ThemeVideos|LocalTrailers|SpecialFeatures`
- `/DisplayPreferences/{id}`、`/System/Ping`、`/Plugins`、`/Devices`
- `/api/danmu/{id}/raw` 返回空数组，避免弹幕插件报错
- 用户头像 `Images/Primary` 不强制 token（返回 LiMe logo）
- `POST /Items/{id}` 返回 204，避免客户端因 405 反复重试
- 外挂字幕走 `/Videos/{id}/{sourceId}/Subtitles/{index}/Stream.{format}`

## Web 界面

`/` 是自带的原生媒体界面，参考 Pelagica 的布局自己实现，**没有前端框架**：

- 首页：随机背景 + 继续观看 + 最近添加
- 媒体库：海报网格、按名称/年份/最近添加/最新一集排序、分页
- 详情：海报/背景、简介、类型、演员、季与单集（单集封面继承剧集海报）、片源直链、外挂字幕、标记已看/收藏
- 管理员可在详情页「手动识别」：搜索 TMDB、选结果或直接填 ID，自动改绑并重新刮削
- **相似推荐**：按「类型交集 + 同演员 + 评分 + 年份」打分，电影只推电影、剧集只推剧集
- 搜索、登录、退出；播放时自动上报进度，能接上续播
- 亮/暗主题可切换，配色取自 LiMe logo；字体和图标全部本地，不依赖外网 CDN
- 详情页可直接唤起本地播放器（PotPlayer 等），见[本地播放器唤起](#本地播放器唤起)
- 整个前端约 60KB（未压缩，JS + CSS），不会出现完整 SPA 那种浏览器内存暴涨

> 浏览器仍然播不了 mkv / H.265（服务端不转码）；mp4/webm 可以直接播，
> 其他容器会复制直链，交给 VLC / 官方客户端。
>
> `/socket` WebSocket 握手保留，官方客户端会连。

## 片头片尾

`GET /MediaSegments/{itemId}` 返回 Jellyfin 10.10 的
`QueryResult<MediaSegmentDto>`（支持 `includeSegmentTypes` 过滤），
片段类型为 `Intro / Outro / Recap / Preview / Commercial`。
数据按**单集**存储，同一部剧不同集各有各的起点和终点。

两种识别方式，可以叠加使用：

**1. 章节（默认开启）**

`ffprobe -show_chapters` 和轨道探测走同一次请求，**没有额外流量**，
实测 1–2