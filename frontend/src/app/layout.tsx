import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'AI Text Summarizer',
  description: 'AI-powered text and PDF summarization platform',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
