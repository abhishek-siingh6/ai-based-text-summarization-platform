'use client'

import { useState, useRef } from 'react'
import { FileText, Upload, X, AlertCircle } from 'lucide-react'
import clsx from 'clsx'

interface InputCardProps {
  onTextSubmit: (text: string, maxLength: string) => void
  onPdfSubmit: (file: File, maxLength: string) => void
  isLoading: boolean
}

type InputMode = 'text' | 'pdf'

export default function InputCard({ onTextSubmit, onPdfSubmit, isLoading }: InputCardProps) {
  const [mode, setMode] = useState<InputMode>('text')
  const [text, setText] = useState('')
  const [pdfFile, setPdfFile] = useState<File | null>(null)
  const [pdfError, setPdfError] = useState<string | null>(null)
  const [maxLength, setMaxLength] = useState<'short' | 'medium' | 'long'>('medium')
  const fileInputRef = useRef<HTMLInputElement>(null)

  const handleTextSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    if (text.trim() && !isLoading) {
      onTextSubmit(text, maxLength)
    }
  }

  const handlePdfUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (file) {
      if (!file.name.endsWith('.pdf')) {
        setPdfError('Only PDF files are accepted')
        return
      }
      if (file.size > 10 * 1024 * 1024) {
        setPdfError('File size must be less than 10MB')
        return
      }
      setPdfError(null)
      setPdfFile(file)
    }
  }

  const handlePdfSubmit = () => {
    if (pdfFile && !isLoading) {
      onPdfSubmit(pdfFile, maxLength)
    }
  }

  const clearPdf = () => {
    setPdfFile(null)
    setPdfError(null)
    if (fileInputRef.current) {
      fileInputRef.current.value = ''
    }
  }

  return (
    <div className="glass-card rounded-xl p-6 animate-fade-in">
      {/* Tab Switcher */}
      <div className="flex gap-2 mb-6">
        <button
          type="button"
          onClick={() => setMode('text')}
          className={clsx(
            'flex-1 py-2.5 px-4 rounded-lg font-medium transition-all duration-300 flex items-center justify-center gap-2',
            mode === 'text'
              ? 'bg-secondary text-white'
              : 'bg-surface text-text-secondary hover:text-text-primary'
          )}
        >
          <FileText className="w-4 h-4" />
          Text
        </button>
        <button
          type="button"
          onClick={() => setMode('pdf')}
          className={clsx(
            'flex-1 py-2.5 px-4 rounded-lg font-medium transition-all duration-300 flex items-center justify-center gap-2',
            mode === 'pdf'
              ? 'bg-secondary text-white'
              : 'bg-surface text-text-secondary hover:text-text-primary'
          )}
        >
          <Upload className="w-4 h-4" />
          PDF
        </button>
      </div>

      {/* Length Selector */}
      <div className="mb-4">
        <label className="text-sm text-text-secondary mb-2 block">Summary Length</label>
        <div className="flex gap-2">
          {(['short', 'medium', 'long'] as const).map((len) => (
            <button
              key={len}
              type="button"
              onClick={() => setMaxLength(len)}
              className={clsx(
                'flex-1 py-2 rounded-lg text-sm font-medium transition-all duration-300 capitalize',
                maxLength === len
                  ? 'bg-accent/20 text-accent border border-accent'
                  : 'bg-surface text-text-secondary hover:text-text-primary'
              )}
            >
              {len}
            </button>
          ))}
        </div>
      </div>

      {/* Text Input */}
      {mode === 'text' && (
        <form onSubmit={handleTextSubmit}>
          <textarea
            value={text}
            onChange={(e) => setText(e.target.value)}
            placeholder="Paste your text here to summarize..."
            className="input-field min-h-[200px] resize-none"
            maxLength={10000}
          />
          <div className="flex justify-between items-center mt-2">
            <span className="text-sm text-text-secondary">
              {text.length.toLocaleString()} / 10,000 characters
            </span>
            <button
              type="submit"
              disabled={!text.trim() || isLoading}
              className="btn-primary flex items-center gap-2"
            >
              {isLoading ? (
                <>
                  <span className="spinner"></span>
                  Processing...
                </>
              ) : (
                'Summarize'
              )}
            </button>
          </div>
        </form>
      )}

      {/* PDF Input */}
      {mode === 'pdf' && (
        <div>
          <input
            ref={fileInputRef}
            type="file"
            accept=".pdf"
            onChange={handlePdfUpload}
            className="hidden"
          />

          {!pdfFile ? (
            <button
              type="button"
              onClick={() => fileInputRef.current?.click()}
              className="w-full min-h-[200px] border-2 border-dashed border-gray-700 rounded-lg flex flex-col items-center justify-center gap-3 hover:border-secondary transition-colors duration-300 cursor-pointer"
            >
              <Upload className="w-10 h-10 text-text-secondary" />
              <div className="text-center">
                <p className="text-text-primary font-medium">Click to upload PDF</p>
                <p className="text-sm text-text-secondary mt-1">Maximum 10MB</p>
              </div>
            </button>
          ) : (
            <div className="bg-surface rounded-lg p-4">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-3">
                  <FileText className="w-8 h-8 text-secondary" />
                  <div>
                    <p className="text-text-primary font-medium truncate max-w-[200px]">
                      {pdfFile.name}
                    </p>
                    <p className="text-sm text-text-secondary">
                      {(pdfFile.size / 1024 / 1024).toFixed(2)} MB
                    </p>
                  </div>
                </div>
                <button
                  type="button"
                  onClick={clearPdf}
                  className="p-2 hover:bg-gray-700 rounded-lg transition-colors"
                >
                  <X className="w-5 h-5 text-text-secondary" />
                </button>
              </div>
            </div>
          )}

          {pdfError && (
            <div className="flex items-center gap-2 mt-2 text-red-400 text-sm">
              <AlertCircle className="w-4 h-4" />
              {pdfError}
            </div>
          )}

          <div className="mt-4">
            <button
              type="button"
              onClick={handlePdfSubmit}
              disabled={!pdfFile || isLoading}
              className="btn-primary w-full flex items-center justify-center gap-2"
            >
              {isLoading ? (
                <>
                  <span className="spinner"></span>
                  Processing...
                </>
              ) : (
                'Extract & Summarize'
              )}
            </button>
          </div>
        </div>
      )}
    </div>
  )
}
