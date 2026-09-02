import { api } from '@/api/axios'
import type { ResumeAnalysisResponse } from '@/type/resumeAnalysis'

export async function postAnalyzeResumeFile(
  file: File,
  targetPosition?: string,
): Promise<ResumeAnalysisResponse> {
  const formData = new FormData()
  formData.append('file', file)

  if (targetPosition) {
    formData.append('target_position', targetPosition)
  }

  try {
    const { data } = await api.post<ResumeAnalysisResponse>(
      '/resume-analysis',
      formData,
    )
    return data
  } catch (err: unknown) {
    console.error('postAnalyzeResumeFile err:', err)
    throw err
  }
}
