# AI-Based Text Summarization Platform - Specification

## 1. Project Overview
- **Project Name**: AI Text Summarizer
- **Type**: Full-stack Web Application
- **Core Functionality**: Accept text/PDF input, process via AI, generate concise meaningful summaries
- **Target Users**: Students, researchers, professionals needing quick document summaries

## 2. Technology Stack

### Frontend
- Next.js 14 with App Router
- React 18
- Tailwind CSS
- TypeScript

### Backend
- Python FastAPI
- OpenAI API (GPT-4 for summarization)
- pdf-parse for PDF text extraction

## 3. UI/UX Specification

### Layout Structure
- Single page application with sections:
  - Header with logo and title
  - Input section (text area + PDF upload)
  - Action button
  - Results display section
  - Footer

### Visual Design
- **Color Palette**:
  - Primary: #1e3a5f (Deep Navy)
  - Secondary: #3b82f6 (Bright Blue)
  - Accent: #10b981 (Emerald Green)
  - Background: #0f172a (Dark Slate)
  - Surface: #1e293b (Slate Gray)
  - Text Primary: #f8fafc (Off White)
  - Text Secondary: #94a3b8 (Muted Gray)
  
- **Typography**:
  - Headings: "Outfit", sans-serif (700 weight)
  - Body: "DM Sans", sans-serif (400/500 weight)
  - Sizes: H1: 2.5rem, H2: 1.75rem, Body: 1rem
  
- **Spacing**: 
  - Section padding: 4rem vertical, 2rem horizontal
  - Component gaps: 1.5rem
  - Border radius: 12px (cards), 8px (buttons)

- **Visual Effects**:
  - Glassmorphism cards with backdrop-blur
  - Subtle gradient overlays
  - Smooth transitions (0.3s ease)
  - Hover scale effects on buttons

### Components
1. **Header**
   - Logo icon + App title
   - Subtle bottom border

2. **Input Card**
   - Tab switcher: Text | PDF
   - Text area (min-height 200px)
   - File upload dropzone
   - Character count display

3. **Summarize Button**
   - Full width, prominent
   - Loading spinner during processing
   - Disabled state when no input

4. **Results Display**
   - Summary output in formatted card
   - Copy to clipboard button
   - Word count statistics

## 4. Functionality Specification

### Core Features
1. **Text Input**
   - Accept plain text up to 10,000 characters
   - Real-time character count
   - Clear text button

2. **PDF Upload**
   - Accept .pdf files up to 10MB
   - Extract text using pdf-parse
   - Show extracted text preview
   - Error handling for corrupted files

3. **Summarization**
   - Send to OpenAI API via backend
   - Configurable summary length (short/medium/long)
   - Display loading state while processing
   - Show error messages for API failures

4. **Output Display**
   - Formatted summary text
   - Word count and reading time estimate
   - Copy functionality

### API Endpoints (Backend)
- `POST /api/summarize-text` - Accept text, return summary
- `POST /api/summarize-pdf` - Accept PDF file, extract text, return summary

## 5. Project Structure
```
AI Project/
├── frontend/           # Next.js application
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   └── lib/
│   ├── package.json
│   └── tailwind.config.js
├── backend/           # FastAPI application
│   ├── main.py
│   ├── requirements.txt
│   └── .env.example
└── README.md
```

## 6. Acceptance Criteria
- [ ] User can input text and receive AI summary
- [ ] User can upload PDF and receive extracted text summary
- [ ] Loading states display during API calls
- [ ] Error messages show for invalid inputs or API failures
- [ ] UI is responsive (mobile/desktop)
- [ ] Backend handles CORS from frontend
- [ ] Environment variables properly configured
