<p align="center">
  <img src="../../assets/hero.png" alt="Project Memory - Codex 專案純文字 Markdown 記憶與交接 Skill" width="100%" />
</p>

<p align="center">
  <strong>語言：</strong>
  <a href="../../README.md">English</a> |
  <a href="README.md">繁體中文</a>
</p>

<p align="center">
  <a href="../../project-memory/SKILL.md"><img src="https://img.shields.io/badge/skill-project--memory-E07856?style=flat" alt="Skill project-memory" /></a>
  <img src="https://img.shields.io/badge/dependencies-zero%20(stdlib)-2ea44f" alt="零依賴" />
  <img src="https://img.shields.io/badge/storage-plain%20Markdown-181717" alt="純 Markdown 儲存" />
  <a href="../../CODEX_MEMORY_SKILL_SPEC.md"><img src="https://img.shields.io/badge/spec-zh--TW-blue" alt="繁體中文規格書" /></a>
</p>

<p align="center">
  <a href="https://github.com/ncusspm25/codex_memory_skill"><img src="https://img.shields.io/github/stars/ncusspm25/codex_memory_skill?style=flat" alt="GitHub stars" /></a>
  <a href="https://github.com/ncusspm25/codex_memory_skill/forks"><img src="https://img.shields.io/github/forks/ncusspm25/codex_memory_skill?style=flat" alt="GitHub forks" /></a>
  <a href="https://github.com/ncusspm25/codex_memory_skill/issues"><img src="https://img.shields.io/github/issues/ncusspm25/codex_memory_skill?style=flat" alt="GitHub issues" /></a>
  <a href="https://github.com/ncusspm25/codex_memory_skill/commits/main"><img src="https://img.shields.io/github/last-commit/ncusspm25/codex_memory_skill?style=flat" alt="Last commit" /></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/-Python%203-3776AB?logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/-Markdown-000000?logo=markdown&logoColor=white" alt="Markdown" />
  <img src="https://img.shields.io/badge/-Codex-10A37F" alt="Codex" />
  <img src="https://img.shields.io/badge/-Claude%20Code-D97757" alt="Claude Code" />
  <img src="https://img.shields.io/badge/-Antigravity-4285F4" alt="Antigravity" />
</p>

> [!WARNING]
> **官方來源與資料安全提醒。** 請僅從 [github.com/ncusspm25/codex_memory_skill](https://github.com/ncusspm25/codex_memory_skill) 安裝 `project-memory`。`memory/` 目錄下的 Markdown 檔為人類可讀寫之專案紀錄，請勿存入 API 金鑰、Token、`.env` 機密或原始對話紀錄。

## 快速導覽

<div align="center">

<table aria-label="Project Memory 快速連結">
<tr>
<td width="33%" align="center">
  <a href="#安裝與初始化">
    <img src="../../assets/icons/install.svg" height="42" alt="安裝與初始化" /><br />
    <strong>安裝與初始化</strong>
  </a><br />
  <sub>純 Python 標準庫 · 不覆寫既有檔</sub>
</td>
<td width="33%" align="center">
  <a href="../../project-memory/references/file-conventions.md">
    <img src="../../assets/icons/architecture.svg" height="42" alt="檔案結構規範" /><br />
    <strong>檔案規範與順序</strong>
  </a><br />
  <sub>4 類核心檔 · 1→4 讀取順序</sub>
</td>
<td width="33%" align="center">
  <a href="../../README.md">
    <img src="../../assets/icons/docs.svg" height="42" alt="English README" /><br />
    <strong>English README</strong>
  </a><br />
  <sub>Full English documentation</sub>
</td>
</tr>
</table>

</div>

<sub>**輕量、本機優先、無須任何外部服務。** 以純 Markdown 檔案保存長期決策、待辦與工作階段摘要，附帶冪等初始化腳本。</sub>

<p align="center"><a href="#安裝與初始化">直接跳至安裝 ↓</a></p>

# Project Memory（`codex_memory_skill`）

將專案長期脈絡、待辦優先序、常見踩雷解法與每次工作摘要保存在專案 `memory/` 目錄下的純 Markdown 檔案中，讓新開啟的 Codex 工作階段不用重頭摸索，也不需要向量資料庫或常駐背景服務。

```text
新會話開局（按 1->4 讀取）-> 開發除錯 -> 工作結束（新增 session-log + 更新異動檔案）
```

> 任何編輯器都能直接打開閱讀修改的純文字記憶系統——零外部 API、零背景 daemon。

| 內含組件 | 路徑 | 功用 |
| --- | --- | --- |
| 核心 Skill | `project-memory/SKILL.md` | 定義回憶專案、初始化／修復、結束寫入摘要與記錄重要決策 4 大流程 |
| 初始化腳本 | `project-memory/scripts/init_memory.py` | 純標準庫 Python 腳本，建立 `memory/` 目錄與預設模板（不覆寫既有檔） |
| 預設模板 | `project-memory/assets/templates/` | 4 份標準模板（`project-memory`、`next-steps`、`known-issues`、`session-summary`） |
| 格式規範 | `project-memory/references/file-conventions.md` | 各檔案欄位結構、讀取順序與更新判斷準則 |
| 設計規格書 | `CODEX_MEMORY_SKILL_SPEC.md` | 原始繁體中文 MVP 規格與明確「不做項目」清單 |

## 安裝與初始化

> [!IMPORTANT]
> 僅需 **Python 3**（標準函式庫即可）與支援 Agent Skills 的工具（Codex、Claude Code、Antigravity 等）。

### 安裝 `project-memory` Skill

**Windows PowerShell：**

```powershell
git clone https://github.com/ncusspm25/codex_memory_skill.git "$env:TEMP\codex_memory_skill"
New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse -Force "$env:TEMP\codex_memory_skill\project-memory" "$HOME\.agents\skills\project-memory"
```

**macOS / Linux：**

```sh
git clone https://github.com/ncusspm25/codex_memory_skill.git /tmp/codex_memory_skill
mkdir -p "$HOME/.agents/skills"
cp -R /tmp/codex_memory_skill/project-memory "$HOME/.agents/skills/project-memory"
```

若要限制僅特定專案或 Codex 專用路徑，可將 `project-memory/` 複製至 `~/.codex/skills/project-memory/` 或專案內的 `.agents/skills/project-memory/`。

### 初始化目標專案的 `memory/`

從 Skill 目錄執行（預設保留既有檔案，僅於加上 `--force` 時覆寫模板）：

```sh
python scripts/init_memory.py --project-root /path/to/your-repo
```

## 使用方式與檔案結構

在 Codex 呼叫 `$project-memory`：

```text
使用 $project-memory 恢復本專案上下文、更新記憶檔案並撰寫精簡交接摘要。
```

```text
memory/
|-- project-memory.md                         # 1. 穩定快照、技術棧、指令與重要架構決策
|-- next-steps.md                             # 2. 目前優先待辦、阻塞事項
|-- session-log/
|   |-- YYYY-MM-DD-HHMM-session-summary.md    # 3. 開局讀取最新 3 份摘要
|-- known-issues.md                           # 4. 遇到疑難或排錯時按需讀取已知坑與解法
```

### MVP 不做的功能

依 [CODEX_MEMORY_SKILL_SPEC.md](../../CODEX_MEMORY_SKILL_SPEC.md) 原訂範圍，第一版刻意保持單純，不包含背景常駐 daemon、自動監聽所有 transcript、向量資料庫或自動修改 Codex 核心行為。

> 若需要跨專案全域歸檔、`SessionStart` Hook 自動注入 5 行索引與每日 00:03 SHA-256 去重排程，歡迎參考進階姊妹專案 [bonobo-mem](https://github.com/ncusspm25/bonobo-mem)。
