# Repository Guidelines

## 專案結構與模組配置

本儲存庫由兩個應用程式組成：

- `backend/`：使用 `uv` 管理的 FastAPI 服務。程式碼位於 `backend/src/backend/`；路由放在 `routers/`、資料模型放在 `schemas/`、商業邏輯與外部服務整合放在 `services/`，設定集中於 `setting/`。
- `frontend/`：採用 Vue 3、TypeScript、Vite、Pinia 與 Tailwind CSS。頁面放在 `frontend/src/pages/`、共用元件放在 `components/`、HTTP 用戶端放在 `api/`、共用型別放在 `type/`，路由設定則位於 `router/`。靜態資源放入 `frontend/public/`。

請勿提交 `.venv/`、`node_modules/`、`dist/` 或快取等產生檔案。

## 建置、測試與開發指令

請在對應的應用程式目錄執行：

```powershell
cd backend
uv sync                       # 安裝鎖定的 Python 相依套件
uv run fastapi dev            # 啟動支援熱重載的 FastAPI 服務

cd frontend
npm ci                        # 依 lockfile 安裝相依套件
npm run dev                   # 啟動 Vite 開發伺服器
npm run type-check            # 檢查 Vue 與 TypeScript 型別
npm run build                 # 型別檢查並建立正式版
npm run preview               # 預覽正式版建置結果
```

開發期間，Vite 會將 `/api` 代理至 `http://127.0.0.1:8000`。

## 程式風格與命名規範

Python 使用四個空白縮排；Vue、TypeScript 與 CSS 使用兩個空白。Python 模組與函式採 `snake_case`，TypeScript 變數與函式採 `camelCase`，Vue 元件檔案採 `PascalCase.vue`，例如 `IssueExampleDialog.vue`。前端匯入優先使用 `@/` 別名。

目前未設定格式化或 lint 工具；修改時請延續鄰近程式碼風格，並在送出前執行型別檢查。

## 測試指南

目前沒有已提交的自動化測試或覆蓋率門檻。至少執行 `npm run type-check` 與 `npm run build`，並手動驗證 PDF 上傳、分析載入狀態、API 錯誤處理及響應式版面。新增測試時，前端測試放在 `src/**/__tests__/`，後端測試放在 `backend/tests/`；測試名稱應清楚描述行為，例如 `test_resume_analysis.py`。

## Commit 與 Pull Request 規範

Git 歷史採用 Conventional Commits，並搭配精簡的繁體中文摘要，例如 `feat: 新增履歷分析頁面`、`fix: 調整履歷評分基準`。每個 commit 應聚焦單一主題，並依內容使用 `feat`、`fix`、`style`、`refactor`、`test`、`docs` 或 `chore`。

Pull request 應說明變更內容、驗證方式並連結相關 issue；視覺調整需附上截圖。若變更 API 契約或環境變數，請特別標示。

## 安全性與設定

請勿提交 `.env`、API 金鑰、使用者履歷或個人資料。Gemini 憑證應設定於 `backend/.env`；只有需要略過本機代理時，才設定 `VITE_API_BASE_URL`。
