import axios from 'axios'
import type { ResumeAnalysisResponse } from '@/type/resumeAnalysis'

const resumeAnalysisAPI = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? '',
})

export async function postAnalyzeResumeFile(
  file: File,
  targetPosition?: string,
): Promise<ResumeAnalysisResponse> {
  const formData = new FormData()
  formData.append('file', file)

  if (targetPosition) {
    formData.append('target_position', targetPosition)
  }

  const { data } = await resumeAnalysisAPI.post<ResumeAnalysisResponse>(
    '/resume-analysis',
    formData,
  )

  return data
}
