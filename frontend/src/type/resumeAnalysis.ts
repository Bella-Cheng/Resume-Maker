/** 履歷分析的整體摘要。 */
export interface Summary {
  /** 摘要標題。 */
  title: string
  /** 摘要內容。 */
  content: string
}

/** 履歷內容修改前後的對照範例。 */
export interface Example {
  /** 原始履歷內容。 */
  original: string
  /** 建議修改後的內容。 */
  improved: string
}

/** 單一履歷評分項目。 */
export interface Score {
  /** 評分項目的唯一識別碼。 */
  id: number
  /** 評分項目名稱。 */
  title: string
  /** 評分分數。 */
  score: number
}

/** 履歷中需要改善的問題。 */
export interface Issue {
  /** 問題的唯一識別碼。 */
  id: number
  /** 此問題所屬評分項目的識別碼。 */
  score_id: number
  /** 問題標題。 */
  title: string
  /** 問題嚴重程度，例如 high、medium 或 low。 */
  severity: string
  /** 履歷中出現此問題的次數。 */
  count: number
  /** 問題的詳細說明。 */
  description: string
  /** 可採取的改善建議。 */
  suggestion: string
  /** 履歷內容修改前後的對照範例。 */
  examples: Example[]
}

/** 履歷分析 API 的回傳資料。 */
export interface ResumeAnalysisResponse {
  /** 上傳的履歷檔名。 */
  filename: string
  /** 使用者指定的目標職缺；未指定時為 null。 */
  target_position: string | null
  /** 履歷整體分數。 */
  score: number
  /** 履歷整體分析摘要。 */
  overview: Summary
  /** 各項履歷評分。 */
  scores: Score[]
  /** 履歷中需要改善的問題清單。 */
  issues: Issue[]
}
