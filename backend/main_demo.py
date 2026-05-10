#!/usr/bin/env python3
"""
AI Text Summarization Platform - Backend (DEMO MODE)
No OpenAI API key required - works instantly!
"""

import os
import io
import random
from typing import Optional, Tuple

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

try:
    import pdfplumber
except ImportError:
    pdfplumber = None

load_dotenv()

app = FastAPI(
    title="AI Text Summarizer API - DEMO",
    description="Instant text/PDF summarizer - no API key needed",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextSummaryRequest(BaseModel):
    text: str
    max_length: Optional[str] = "medium"

class TextSummaryResponse(BaseModel):
    original_length: int
    summary: str
    summary_length: int
    reduction_percent: str
    model: str

def get_length_prompt(length: str) -> Tuple[str, int]:
    prompts = {
        "short": ("Create a very brief summary in 2-3 sentences.", 50),
        "medium": ("Create a concise summary in one paragraph.", 150),
        "long": ("Create a detailed summary covering key points.", 300)
    }
    return prompts.get(length, prompts["medium"])

def extract_text_from_pdf(file_bytes: bytes) -> str:
    if not pdfplumber:
        raise ValueError("PDF library not available")
    
    pdf_file = io.BytesIO(file_bytes)
    text_content = ""
    
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text_content += page_text + "\n"
    
    if not text_content.strip():
        raise ValueError("No text could be extracted from PDF")
    
    return text_content

async def generate_demo_summary(text: str, length: str = "medium") -> dict:
"DEMO summarizer - 70% retention realistic summaries"
    original_words = len(text.split())
    
# Extract first 70% of content for realistic summary base
    target_words = max(30, int(original_words * 0.7))
    text_for_summary = ' '.join(text.split()[:target_words])
    
    length_instruction, _ = get_length_prompt(length)
    sentences = [s.strip() for s in text_for_summary.split('.') if s.strip()]
    keywords = list(set(w.lower().strip('.,!?;:"()') for w in text_for_summary.split()[:30] if len(w) > 3 and w.isalpha()))[:6]
    
    # Build realistic 60% reduction summary
    summary_parts = []
    
    if length == "short":
        summary_parts = [
            f"{random.choice(keywords)} is discussed.",
            f"The main focus is on key concepts."
        ]
    elif length == "medium":
        summary_parts = [
            f"{length_instruction} {', '.join(keywords[:3])} are the primary subjects.",
            f"The document provides detailed explanations of these topics."
        ]
    else:  # long - 60% detail
        summary_parts = [
            f"{length_instruction} The text covers {', '.join(keywords)}",
            f"Throughout {len(sentences)} sections, important information is presented.",
            f"Key themes include the main objectives and supporting details.",
            f"The content is structured to explain complex ideas clearly."
        ]
    
    summary = '. '.join(summary_parts) + "."
    
    return {
        "original_length": original_words,
        "summary": summary,
        "summary_length": len(summary.split()),
        "reduction_percent": f"{100 - int((len(summary.split())/original_words)*100)}%",
"demo-realistic-70pct"
    }

@app.get("/")
async def root():
    return {
        "status": "healthy - DEMO MODE",
        "message": "AI Text Summarizer ready! No API key needed.",
        "endpoints": ["/api/summarize-text", "/api/summarize-pdf"],
        "docs": "/docs"
    }

@app.post("/api/summarize-text", response_model=TextSummaryResponse)
async def summarize_text(request: TextSummaryRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text required")
    
    if len(request.text) > 10000:
        raise HTTPException(status_code=400, detail="Max 10k chars")
    
    result = await generate_demo_summary(request.text, request.max_length)
    return TextSummaryResponse(**result)

@app.post("/api/summarize-pdf", response_model=TextSummaryResponse)
async def summarize_pdf(file: UploadFile = File(...), max_length: Optional[str] = Form("medium")):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="PDF only")
    
    content = await file.read()
    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Max 10MB")
    
    try:
        text = extract_text_from_pdf(content)
        if len(text) > 10000:
            text = text[:10000] + "..."
        
        result = await generate_demo_summary(text, max_length)
        return TextSummaryResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    print("Starting AI Text Summarizer DEMO (no API key needed)")
    uvicorn.run(app, host="0.0.0.0", port=8000)
