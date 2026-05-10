'use client'

import { useState } from 'react'
import { Copy, Check, Clock, FileText, Sparkles } from 'lucide-react'
import clsx from 'clsx'

interface ResultsDisplayProps {
  summary: string
  originalLength: number
  summaryLength: number
  model: string
  onClear: () => void
}

export default function ResultsDisplay({
  summary,
  originalLength,
  summaryLength,
  model,
  onClear,
}: ResultsDisplayProps) {
  const [copied, setCopied] = useState(false)

  const handleCopy = async () => {
    await navigator.clipboard.writeText(summary)
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
  }

  const readingTime = Math.max(1, Math.ceil(summaryLength / 200))

  return (
    <div className="glass-card rounded-xl p-6 animate-fade-in">
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center gap-2">
          <Sparkles className="w-5 h-5 text-accent" />
          <h2 className="font-heading text-lg font-semibold text-text-primary">
            Summary
          </h2>
        </div>
        <button
          onClick={onClear}
          className="text-sm text-text-secondary hover:text-text-primary transition-colors"
        >
          Clear
        </button>
      </div>

      {/* Summary Content */}
      <div className="bg-surface/50 rounded-lg p-4 mb-4">
        <p className="text-text-primary leading-relaxed whitespace-pre-wrap">
          {summary}
        </p>
      </div>

      {/* Actions */}
      <div className="flex gap-3 mb-4">
        <button
          onClick={handleCopy}
          className={clsx(
            'flex-1 py-2.5 px-4 rounded-lg font-medium transition-all duration-300 flex items-center justify-center gap-2',
            copied
              ? 'bg-accent/20 text-accent'
              : 'bg-surface text-text-secondary hover:text-text-primary'
          )}
        >
          {copied ? (
            <>
              <Check className="w-4 h-4" />
              Copied!
            </>
          ) : (
            <>
              <Copy className="w-4 h-4" />
              Copy Summary
            </>
          )}
        </button>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-3 gap-3">
        <div className="bg-surface rounded-lg p-3 text-center">
          <FileText className="w-4 h-4 text-secondary mx-auto mb-1" />
          <p className="text-xs text-text-secondary">Original</p>
          <p className="text-sm font-semibold text-text-primary">
            {originalLength.toLocaleString()} words
          </p>
        </div>
        <div className="bg-surface rounded-lg p-3 text-center">
          <Sparkles className="w-4 h-4 text-accent mx-auto mb-1" />
          <p className="text-xs text-text-secondary">Summary</p>
          <p className="text-sm font-semibold text-text-primary">
            {summaryLength.toLocaleString()} words
          </p>
        </div>
        <div className="bg-surface rounded-lg p-3 text-center">
          <Clock className="w-4 h-4 text-secondary mx-auto mb-1" />
          <p className="text-xs text-text-secondary">Reading Time</p>
          <p className="text-sm font-semibold text-text-primary">
            ~{readingTime} min
          </p>
        </div>
      </div>

      {/* Model Info */}
      <p className="text-xs text-text-secondary text-center mt-4">
        Generated with {model}
      </p>
    </div>
  )
}
