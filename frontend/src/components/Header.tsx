'use client'

import { FileText, Sparkles } from 'lucide-react'

interface HeaderProps {
  title?: string
}

export default function Header({ title = 'AI Text Summarizer' }: HeaderProps) {
  return (
    <header className="w-full py-6 px-4 border-b border-gray-800">
      <div className="max-w-4xl mx-auto flex items-center justify-center gap-3">
        <div className="relative">
          <div className="absolute inset-0 bg-secondary/20 blur-xl rounded-full"></div>
          <div className="relative bg-gradient-to-br from-secondary to-accent p-2.5 rounded-xl">
            <Sparkles className="w-6 h-6 text-white" />
          </div>
        </div>
        <h1 className="font-heading text-2xl md:text-3xl font-bold text-text-primary">
          {title}
        </h1>
      </div>
      <p className="max-w-4xl mx-auto text-center mt-2 text-text-secondary text-sm">
        Transform long documents into concise, meaningful summaries with AI
      </p>
    </header>
  )
}
