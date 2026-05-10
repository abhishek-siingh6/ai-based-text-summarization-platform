# AI Text Summarization Platform 🚀

## Features
- ✅ Text input summarization
- ✅ PDF upload & text extraction
- ✅ Adjustable summary length
- ✅ Modern glassmorphism UI
- ✅ Copy to clipboard
- ✅ Responsive design

## Quick Start

### 1. Backend (Already Running)
```
Backend is running at: http://localhost:8000
Test it: http://localhost:8000
```

### 2. Install Node.js
Download from: https://nodejs.org (LTS version ~21.x)
```
Expected: v18+ or v20+
```

### 3. Start Frontend
```bash
cd "c:/Users/siing/Downloads/AI Project/frontend"
npm install
npm run dev
```
Frontend opens at: **http://localhost:3000**

## Complete Setup

### Backend
1. Add OpenAI key to `backend/.env`:
```
OPENAI_API_KEY=sk-...
```
2. Run: `python backend/main.py` (already running)

### Frontend
1. Install Node.js if missing
2. ```bash
cd frontend
npm install
npm run dev
```

## Troubleshooting
**"localhost refused to connect"**
- Frontend not started (`npm run dev`)
- Node.js not installed
- Wrong port (use 3000, not 8000)

**Test Backend:**
Browser: http://localhost:8000 (should show JSON)

## Scripts
- `start-backend.bat` - Backend
- Frontend: `npm run dev`

## File Structure
```
AI Project/
├── backend/           # FastAPI + OpenAI
├── frontend/          # Next.js 14 + Tailwind
├── README.md
├── SPEC.md
└── TODO.md (completed)
```

## API Documentation
http://localhost:8000/docs (Swagger UI)

**Project is complete and backend tested! Install Node.js to run frontend.**
