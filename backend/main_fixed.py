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
    """DEMO summarizer - works without API key"""
    length_instruction, _ = get_length_prompt(length)
    
    # Intelligent mock summaries based on text analysis
    # Target ~60% reduction (i.e., keep ~40% words from the input for the summary)
    tokens = text.split()
    # Use tokens directly so summary length always scales.
    keywords = [w.lower() for w in tokens[:200] if len(w) > 3][:10]



    
    
    # Ensure summary length scales with input size.
    # We build a summary that is based on the first N target words,
    # then optionally trim/extend based on requested length.
    # Keep more words in demo mode so reductions are not extreme.
    if length == "short":
        keep_ratio = 0.5   # ~50% reduction
    elif length == "long":
        keep_ratio = 0.8   # ~20% reduction
    else:
        keep_ratio = 0.65  # medium: ~35% reduction


    summary_target_words = max(30, int(len(tokens) * keep_ratio))
    summary_target_words = min(summary_target_words, max(80, len(tokens)))

    summary_tokens = tokens[:summary_target_words]
    summary_text = " ".join(summary_tokens)

    # Add a tiny framing sentence so the output isn't a raw excerpt.
    first_keyword = (keywords[0] if keywords else "the topic")
    if length == "short":
        summary = f"{length_instruction} The main idea is {first_keyword}. {summary_text}"
    elif length == "long":
        summary = (
            f"{length_instruction} Key themes include {', '.join(keywords[:5]) if keywords else first_keyword}. "
            f"{summary_text}"
        )
    else:
        summary = f"{length_instruction} Key points revolve around {first_keyword}. {summary_text}"

    
    return {
        "original_length": len(text.split()),
        "summary": summary,
        "summary_length": len(summary.split()),
        "model": "demo-gpt-4o-mini"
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
    print("🚀 Starting AI Text Summarizer DEMO (no API key needed)")
    uvicorn.run(app, host="0.0.0.0", port=8000)
