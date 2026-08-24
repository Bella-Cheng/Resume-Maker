from pydantic import BaseModel

class Summary(BaseModel):
    title: str
    content: str

class Example(BaseModel):
    original: str
    improved: str


class Score(BaseModel):
    id: int
    title: str
    score: int


class Issue(BaseModel):
    id: int
    score_id: int
    title: str
    severity: str
    count: int
    description: str
    suggestion: str
    examples: list[Example]

# resume-analysis API 回傳的資料結構
class ResumeAnalysisResponse(BaseModel):
    filename: str
    target_position: str | None
    score: int
    overview: Summary
    scores: list[Score]
    issues: list[Issue]

# Gemini API 回傳的資料結構
class ResumeAnalysis(BaseModel):
    score: int
    overview: Summary
    scores: list[Score]
    issues: list[Issue]

"""
結構範例：
{
  "filename": "resume.pdf",
  "target_position": "Backend Engineer",
  "score": 82,
  "overview": {
    "title": "履歷總體評估",
    "content": "履歷已有良好基礎，但工作成果量化、技能佐證與職缺匹配度仍有改善空間。"
  },
  "scores": [
    {
      "id": 1,
      "title": "成果具體度",
      "score": 68
    },
    {
      "id": 2,
      "title": "技能佐證",
      "score": 75
    },
    {
      "id": 3,
      "title": "職缺匹配度",
      "score": 71
    }
  ],
  "issues": [
    {
      "id": 1,
      "score_id": 1,
      "title": "工作成果不夠具體",
      "severity": "high",
      "count": 4,
      "description": "工作經歷中有 4 處主要描述負責事項，但缺少成果、規模或實際影響。",
      "suggestion": "補充數量、比例、時間、使用者規模或實際改善成果。",
      "examples": [
        {
          "original": "負責公司後台系統開發",
          "improved": "開發 8 個後台核心功能，將人工處理流程縮短 25%。"
        }
      ]
    },
    {
      "id": 2,
      "score_id": 1,
      "title": "專案成果缺乏量化數據",
      "severity": "medium",
      "count": 2,
      "description": "專案經歷有描述完成的功能，但沒有說明實際成果。",
      "suggestion": "補充功能數量、效能改善幅度或使用規模。",
      "examples": [
        {
          "original": "完成會員管理系統",
          "improved": "完成包含會員查詢、權限管理等 6 項功能的會員管理系統。"
        }
      ]
    },
    {
      "id": 3,
      "score_id": 2,
      "title": "技能缺乏經歷佐證",
      "severity": "medium",
      "count": 3,
      "description": "Skills 中列出 Docker、TypeScript、Vitest，但工作與專案經歷沒有說明實際使用情境。",
      "suggestion": "在工作經歷或專案中補充這些技術實際解決的問題。",
      "examples": [
        {
          "original": "技能：Docker",
          "improved": "使用 Docker 建立一致的開發與部署環境，降低團隊環境設定差異。"
        }
      ]
    },
    {
      "id": 4,
      "score_id": 3,
      "title": "目標職缺關鍵字不足",
      "severity": "medium",
      "count": 2,
      "description": "履歷與 Backend Engineer 職位相關，但缺少 API 設計與資料庫相關描述。",
      "suggestion": "如果實際有相關經驗，可以在工作或專案經歷中補充。",
      "examples": [
        {
          "original": "開發公司內部管理系統",
          "improved": "使用 FastAPI 設計 REST API，並透過 PostgreSQL 處理內部管理系統資料。"
        }
      ]
    },
    {
      "id": 5,
      "score_id": 3,
      "title": "後端相關專案描述不足",
      "severity": "low",
      "count": 1,
      "description": "部分專案只有列出名稱與使用技術，沒有說明負責內容。",
      "suggestion": "補充自己負責的後端功能、使用的技術以及解決的問題。",
      "examples": [
        {
          "original": "履歷分析系統：Python、FastAPI",
          "improved": "使用 FastAPI 建立履歷分析 API，解析使用者上傳的 PDF 履歷並串接 AI API 產生改善建議。"
        }
      ]
    }
  ]
}
"""