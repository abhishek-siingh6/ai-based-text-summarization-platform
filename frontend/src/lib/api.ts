import axios from 'axios'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export interface SummaryResponse {
  original_length: number
  summary: string
  summary_length: number
  model: string
}

export interface TextSummaryRequest {
  text: string
  max_length?: 'short' | 'medium' | 'long'
}

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export async function summarizeText(
  text: string,
  maxLength: 'short' | 'medium' | 'long' = 'medium'
): Promise<SummaryResponse> {
  const response = await apiClient.post<TextSummaryRequest, { data: SummaryResponse }>(
    '/api/summarize-text',
    { text, max_length: maxLength }
  )
  return response.data
}

export async function summarizePdf(
  file: File,
  maxLength: 'short' | 'medium' | 'long' = 'medium'
): Promise<SummaryResponse> {
  const formData = new FormData()
  formData.append('file', file)
  formData.append('max_length', maxLength)

  const response = await apiClient.post<FormData, { data: SummaryResponse }>(
    '/api/summarize-pdf',
    formData,
    {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    }
  )
  return response.data
}
