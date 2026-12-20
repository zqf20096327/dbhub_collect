[English](#english) | [繁體中文](#繁體中文)

# English

# Antigravity Chat Exporter Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)

A zero-dependency Python script packaged as a native Antigravity Agent Skill. This tool empowers your local AI assistant to extract your complete Antigravity chat history from local SQLite databases and export them as structured Markdown files. It provides automated categorization and nesting of exported files corresponding to user-defined UI Workspaces (Projects).

## System Features

* **End-to-End History Extraction**: Bypasses UI context window truncation to retrieve the absolute full chat history of long-running projects.
* **Native Protobuf Parsing**: Executes raw `steps` extraction from the local database using a lightweight, custom binary parser. Eliminates external dependencies such as `protoc` or `grpcio`.
* **Workspace Auto-Categorization**: Automatically maps conversation UUIDs to the custom "Projects" established in the Antigravity UI, organizing exported `.md` files into structured directory hierarchies.
* **Agentic Integration**: Provides a native `SKILL.md` instruction set.

## Installation

### Automated Installation via Antigravity Prompt (Recommended)
You can simply copy the following prompt and paste it into your Antigravity chat to let the agent handle the installation automatically:

```text
Please download the repository from https://github.com/william00115511/antigravity-chat-exporter-skill and install it into my Antigravity skills directory (`~/.gemini/config/skills/`). Ensure the folder structure is maintained and the `SKILL.md` is correctly placed.
```

### Manual Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/william00115511/antigravity-chat-exporter-skill.git
   ```
2. Move the `antigravity-chat-exporter-skill` directory into the local Antigravity skills path:
   * **Windows**: `C:\Users\<username>\.gemini\config\skills\`
   * **Mac/Linux**: `~/.gemini/config/skills\`

## Usage (Agentic Workflow)

Following installation, issue natural language commands directly to the Antigravity agent:
> *"Please export my chat history."*
> *"Backup my Antigravity conversations to my desktop."*

The agent will parse the `SKILL.md` protocol and execute the export pipeline autonomously.

## Usage (CLI Execution)

For manual terminal execution, navigate to the `scripts` directory and execute the following parameters:

```bash
# Export all conversations to Desktop (auto-categorized)
python export_chats.py

# Export a specific conversation by ID
python export_chats.py --id <conversation_id>

# Specify a custom output path
python export_chats.py --out /path/to/backup_folder
```

## System Architecture
1. **Database Interrogation**: Scans target path `~/.gemini/antigravity/conversations/*.db`.
2. **Binary Parsing**: Extracts the `step_payload` (protobuf blob), isolates human and assistant interactions, and filters out internal inference processes (`<think>`).
3. **Metadata Mapping**: Cross-references `~/.gemini/config/projects` (UI project configurations) and `agyhub_summaries_proto.pb` (global summary blob) to map conversation IDs to their origin workspaces.

## License
This project is licensed under the MIT License. The MIT License is a permissive free software license originating at the Massachusetts Institute of Technology, allowing users to freely modify, distribute, and use the software for commercial or private purposes with minimal restrictions.

---

<br>
<br>

# 繁體中文

# Antigravity Chat Exporter Skill

本專案為一個無外部依賴的 Python 腳本，並封裝為原生的 Antigravity Agent Skill。該系統賦予本機 AI 助理讀取底層 SQLite 對話紀錄庫的權限，能無損地將完整對話匯出為 Markdown 格式，同時具備將匯出檔案對齊至 UI 介面工作區 (Projects) 的自動歸檔機制。

## 系統核心功能

* **無截斷完整歷史匯出**：繞過前端介面的快取與截斷限制，從資料庫底層提取超長專案的完整對話紀錄。
* **原生二進位解析**：內建輕量化 Protobuf 解析器，直接讀取 `steps` 二進位結構，免除 `protoc` 或 `grpcio` 等外部編譯套件依賴。
* **工作區架構自動映射**：自動比對底層 Metadata 與 UI 設定檔，精準將對話 UUID 映射至使用者定義的「專案名稱」，建立結構化的分類目錄。
* **Agentic 工作流整合**：內附標準 `SKILL.md`，安裝後系統可直接透過自然語言指令觸發備份程序。

## 安裝指南

### 透過 Antigravity 自動安裝 (推薦)
你可以直接複製以下 Prompt 貼給你的 Antigravity 助理，讓系統自動為你完成下載與安裝程序：

```text
請幫我從 https://github.com/william00115511/antigravity-chat-exporter-skill 下載專案原始碼，並將其安裝至我的 Antigravity 技能庫目錄 (`~/.gemini/config/skills/`)。請確保資料夾結構完整且 `SKILL.md` 就緒可用。
```

### 手動安裝
1. Clone 專案原始碼：
   ```bash
   git clone https://github.com/william00115511/antigravity-chat-exporter-skill.git
   ```
2. 將 `antigravity-chat-exporter-skill` 資料夾移至 Antigravity 技能庫目錄下：
   * **Windows**: `C:\Users\<username>\.gemini\config\skills\`
   * **Mac/Linux**: `~/.gemini/config/skills\`

## 使用方式 (AI 助理代理)

安裝完畢後，於對話中向 Antigravity 發送指令：
> *"幫我匯出所有的聊天紀錄"*
> *"請備份特定專案的對話紀錄至桌面"*

系統將自動調用 `SKILL.md` 協定，於背景執行匯出與分類程序。

## 使用方式 (終端機 CLI)

開發者亦可進入 `scripts` 目錄，透過終端機手動傳遞參數執行：

```bash
# 匯出所有對話至預設路徑 (桌面) 並自動建立專案分類資料夾
python export_chats.py

# 針對單一對話 ID 進行匯出
python export_chats.py --id <conversation_id>

# 指定自訂的匯出絕對路徑
python export_chats.py --out C:\你的備份\資料夾路徑
```

## 系統架構與運作原理
1. **資料庫掃描**：自動遍歷 `~/.gemini/antigravity/conversations/*.db` 下之所有 SQLite 檔案。
2. **資料萃取與過濾**：解析 Protobuf 二進位區塊 (`step_payload`)，過濾內部推論路徑 (`<think>`) 與系統日誌，僅保留最終端之人機互動文本。
3. **映射演算法**：跨檔案分析 `~/.gemini/config/projects` (UI 專案定義檔) 與 `agyhub_summaries_proto.pb` (全域摘要檔)，還原每一筆對話最初所屬的工作區。

## 授權條款
本專案採用 MIT License 授權。MIT 授權條款為一種寬鬆的開源軟體授權，允許使用者在極少限制的情況下（僅需保留原始版權與授權聲明），自由修改、散佈及商業化使用本軟體。
