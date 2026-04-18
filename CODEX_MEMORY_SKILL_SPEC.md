# Codex 簡化版 Memory Skill 規格

## 目標

做一個適合 Codex 使用的簡化版 memory skill。

重點不是做成大型常駐系統，而是先做到：

- 好安裝
- 好維護
- 對日常開發真的有幫助
- 不需要額外後端服務

## 核心定位

這個 skill 要解決的問題是：

- 每次開新 session，Codex 很容易忘記上次做到哪
- 專案重要決策、常用指令、已知坑容易散落
- 使用者需要一個簡單方式保存「專案記憶」和「工作交接」

## MVP 功能

### 1. 專案長期記憶

用一份固定檔案保存穩定資訊，例如：

- 專案目的
- 技術棧
- 執行 / 測試 / 部署指令
- 程式碼風格
- 使用者偏好
- 重要架構決策

建議檔名：

```text
memory/project-memory.md
```

### 2. Session 摘要紀錄

每次工作結束後，產生一份簡短摘要，內容包含：

- 今天做了什麼
- 改了哪些檔案
- 解了哪些問題
- 還沒做完的是什麼
- 下一步建議

建議目錄：

```text
memory/session-log/
```

建議檔名格式：

```text
YYYY-MM-DD-HHMM-session-summary.md
```

### 3. 已知問題紀錄

集中記錄常見錯誤與解法，例如：

- 啟動失敗原因
- 部署踩雷
- Firebase / GitHub Pages / 環境變數常見錯誤

建議檔名：

```text
memory/known-issues.md
```

### 4. 下一步待辦

保存目前最重要的待辦與建議優先順序。

建議檔名：

```text
memory/next-steps.md
```

### 5. 快速回憶入口

skill 在新 session 開始時，優先讀以下內容：

1. `memory/project-memory.md`
2. `memory/next-steps.md`
3. `memory/session-log/` 最近 3 份摘要
4. `memory/known-issues.md`

目的：

- 快速理解現況
- 不重踩同樣的坑
- 知道接下來優先做什麼

## 不做的功能

第一版先不要做下面這些高複雜度內容：

- 背景常駐 daemon
- 自動監聽所有 transcript
- 向量資料庫 / embedding search
- 所有對話自動壓縮
- 多平台共用大型記憶系統
- 自動修改 Codex 核心行為

## 資料結構建議

```text
memory/
  project-memory.md
  known-issues.md
  next-steps.md
  session-log/
    2026-04-19-2300-session-summary.md
```

## 每個檔案建議格式

### project-memory.md

建議章節：

- 專案簡介
- 技術棧
- 開發指令
- 測試方式
- 部署方式
- 架構決策
- 使用者偏好
- 注意事項

### known-issues.md

每筆問題可包含：

- 問題描述
- 觸發條件
- 解法
- 是否已解決

### next-steps.md

建議格式：

- 最高優先
- 次優先
- 之後再做
- 阻塞事項

### session summary

每份摘要建議包含：

- 日期時間
- 本次目標
- 已完成
- 修改檔案
- 未完成
- 下一步

## Skill 行為建議

### 行為 1：回憶專案

當使用者要求：

- 回顧目前專案
- 上次做到哪
- 給我接手摘要

skill 應該：

1. 讀取 `project-memory.md`
2. 讀取 `next-steps.md`
3. 讀取最近幾份 session summary
4. 產出精簡摘要

### 行為 2：寫入本次摘要

當一次任務快結束時，skill 應該：

1. 根據本次工作內容生成摘要
2. 寫入 `session-log/` 新檔
3. 視需要更新 `next-steps.md`
4. 視需要補充 `known-issues.md`

### 行為 3：記住新決策

當專案出現重要決策時，skill 應該更新 `project-memory.md`，例如：

- 技術選型
- 資料流設計
- 部署方案
- 權限策略

## 實作方式建議

第一版可以很簡單：

- 純 Markdown 檔案
- 不依賴資料庫
- 不依賴外部 API
- 由 skill 負責讀寫與整理

如果之後要升級，再考慮：

- JSON 索引
- 全文搜尋
- embedding / vector search
- session 自動分類

## MVP 驗收標準

完成後至少要能做到：

1. 新開 session 時，能快速讀取最近記憶
2. 任務結束時，能產生一份 session summary
3. 能持續累積專案長期記憶
4. 使用者能直接打開這些 markdown 檔手動閱讀
5. 即使沒有任何外部服務，整套也能運作

## 後續可能升級

第二版可以考慮增加：

- 記憶搜尋指令
- 自動產生交接摘要
- 根據檔名或模組分類記憶
- 常見錯誤自動收斂到 `known-issues.md`
- 多專案共用 memory skill 模板

## 一句話總結

這個 Codex memory skill 的第一版，應該是一套「以 Markdown 為核心的專案記憶與交接系統」，而不是重型的自動化記憶平台。
