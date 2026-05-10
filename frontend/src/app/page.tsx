'use client'

import { useState } from 'react'
import { AlertCircle } from 'lucide-react'
import Header from '@/components/Header'
import InputCard from '@/components/InputCard'
import ResultsDisplay from '@/components/ResultsDisplay'
import { summarizeText, summarizePdf, SummaryResponse } from '@/lib/api'

export default function Home() {
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [result, setResult] = useState<SummaryResponse | null>(null)

  const handleTextSubmit = async (text: string, maxLength: string) => {
    setIsLoading(true)
    setError(null)
    setResult(null)

    try {
      const response = await summarizeText(text, maxLength as 'short' | 'medium' | 'long')
      setResult(response)
    } catch (err: any) {
      setError(err.response?.data?.detail || err.message || 'Failed to generate summary')
    } finally {
      setIsLoading(false)
    }
  }

  const handlePdfSubmit = async (file: File, maxLength: string) => {
    setIsLoading(true)
    setError(null)
    setResult(null)

    try {
      const response = await summarizePdf(file, maxLength as 'short' | 'medium' | 'long')
      setResult(response)
    } catch (err: any) {
      setError(err.response?.data?.detail || err.message || 'Failed to process PDF')
    } finally {
      setIsLoading(false)
    }
  }

  const handleClear = () => {
    setResult(null)
    setError(null)
  }

  return (
    <main className="min-h-screen bg-background">
      {/* Background Effects */}
      <div className="fixed inset-0 pointer-events-none">
        <div className="absolute top-0 left-1/4 w-96 h-96 bg-secondary/5 rounded-full blur-3xl"></div>
        <div className="absolute bottom-0 right-1/4 w-96 h-96 bg-accent/5 rounded-full blur-3xl"></div>
      </div>

      <div className="relative z-10 max-w-4xl mx-auto px-4 py-8">
        <Header />

        {/* Error Message */}
        {error && (
          <div className="mt-6 glass-card rounded-xl p-4 border-red-500/30 bg-red-500/10 animate-fade-in">
            <div className="flex items-center gap-3 text-red-400">
              <AlertCircle className="w-5 h-5" />
              <p>{error}</p>
            </div>
          </div>
        )}

        {/* Results or Input */}
        {result ? (
          <div className="mt-6">
            <ResultsDisplay
              summary={result.summary}
              originalLength={result.original_length}
              summaryLength={result.summary_length}
              model={result.model}
              onClear={handleClear}
            />
          </div>
        ) : (
          <div className="mt-6">
            <InputCard
              onTextSubmit={handleTextSubmit}
              onPdfSubmit={handlePdfSubmit}
              isLoading={isLoading}
            />
          </div>
        )}

        {/* Footer */}
        <footer className="mt-12 text-center text-sm text-text-secondary">
          <p>AI Text Summarizer • Powered by OpenAI GPT-4</p>
        </footer>
      </div>
    </main>
  )
}
