# 履歷光 ResumeRay

履歷光是一個 AI 履歷健檢工具。使用者可上傳 PDF 履歷並選填目標職缺，系統會擷取履歷文字、交由 Gemini 分析，再呈現整體競爭力分數、重點評分項目、優先改善建議，以及修改前後的內容範例。

## 實作結果
 - [操作影片](https://youtu.be/Q_Htmq8vaPI)
 - [部屬網站](https://resume-frontend-wsdy.onrender.com/)

## 主要功能

- 上傳或拖曳 PDF 履歷，前端限制檔案大小為 10 MB
- 選填目標職缺；未填寫時由 AI 依履歷內容判斷分析方向
- 產生整體評分、履歷摘要及最多三項重點評分
- 依嚴重程度整理可執行的改善建議
- 以對話框呈現履歷原文與改善後範例
- 提供分析載入狀態、錯誤提示與響應式介面

## 技術架構

| 範圍 | 技術 |
| --- | --- |
| 前端 | Vue 3、TypeScript、Vite、Pinia、Vue Router、Tailwind CSS、Axios |
| 後端 | Python、FastAPI、Pydantic、PyPDF、Google Gen AI SDK |
| 套件管理 | npm、uv |

```text
履歷產生器/
├─ backend/
│  └─ src/backend/
│     ├─ routers/        # API 路由
│     ├─ schemas/        # Pydantic 資料模型
│     ├─ services/       # Gemini 分析服務
│     └─ setting/        # 環境設定
└─ frontend/
   ├─ public/            # 靜態資源
   └─ src/
      ├─ api/            # Axios 與 API 呼叫
      ├─ components/     # 共用 Vue 元件
      ├─ pages/          # 頁面元件
      ├─ router/         # 路由設定
      └─ type/           # TypeScript 型別
```

## 環境需求

- Python 3.14 以上
- [uv](https://docs.astral.sh/uv/)
- Node.js `^22.18.0` 或 `>=24.12.0`
- npm
- Gemini API 金鑰

## 安裝與啟動

### 1. 啟動後端

進入後端目錄並安裝相依套件：

```powershell
cd backend
uv sync
```

在 `backend/.env` 建立 Gemini 設定：

```dotenv
GEMINI_API_KEY=你的_Gemini_API_金鑰
```

啟動 FastAPI 開發伺服器：

```powershell
uv run fastapi dev
```

後端預設位於 `http://127.0.0.1:8000`，互動式 API 文件位於 `http://127.0.0.1:8000/docs`。

### 2. 啟動前端

另開終端機執行：

```powershell
cd frontend
npm ci
npm run dev
```

依終端機顯示的網址開啟頁面。開發環境會將 `/api` 自動代理至 `http://127.0.0.1:8000`。

若前後端分開部署，可在 `frontend/.env.local` 指定後端網址：

```dotenv
VITE_API_BASE_URL=https://api.example.com
```

## API

### `POST /resume-analysis`

以 `multipart/form-data` 上傳履歷：

| 欄位 | 必填 | 說明 |
| --- | --- | --- |
| `file` | 是 | PDF 履歷檔案 |
| `target_position` | 否 | 目標職缺名稱 |

回應包含檔名、目標職缺、整體分數、摘要、動態評分項目與改善問題。每項問題會附上嚴重程度、建議及修改範例。

## 建置與檢查

```powershell
cd frontend
npm run type-check     # 檢查 Vue 與 TypeScript 型別
npm run build          # 建立正式版前端
npm run preview        # 在本機預覽建置結果
```

目前專案尚未建立自動化測試。提交變更前，請至少完成前端型別檢查與正式版建置，並手動驗證 PDF 上傳及分析流程。

## 安全性提醒

請勿將 `.env`、API 金鑰、真實履歷或其他個人資料提交至 Git。後端目前會讀取上傳的 PDF 內容並傳送至 Gemini 進行分析，部署前應補充隱私政策、存取控制與檔案大小限制等防護措施。
