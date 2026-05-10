"""
AI Text Summarization Platform - Backend
FastAPI application for text and PDF summarization using OpenAI API
"""

import os
import io
from typing import Optional
from dotenv import load_dotenv

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import openai
import pdfplumber

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="AI Text Summarizer API",
    description="Backend API for AI-powered text and PDF summarization",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mock OpenAI - No API key required (demo mode)
async def mock_openai_summary(text: str, length: str = "medium") -> dict:
    \"\"\"Mock summary for demo without API key\"\"\"
    length_instruction, _ = get_length_prompt(length)
    
    mock_summaries = [
        f"{length_instruction} The provided text discusses {text[:100].lower()} and contains key information about the main topic.",
        f"Summary ({length}): The document covers essential concepts related to {text.split()[0:3]} with detailed explanations.",
        "Comprehensive overview: This text appears to be educational/professional content requiring AI processing for optimal summarization."
    ]
    
    import random
    summary = random.choice(mock_summaries)
    
    return {
        \"original_length\": len(text.split()),
        \"summary\": summary,
        \"summary_length\": len(summary.split()),
        \"model\": \"demo-gpt-4o-mini\"
    }

# Use mock for demo
generate_summary = mock_openai_summary

# Original OpenAI code (commented)
# openai.api_key = os.getenv(\"OPENAI_API_KEY\", \"\")


class TextSummaryRequest(BaseModel):
    """Request model for text summarization"""
    text: str
    max_length: Optional[str] = "medium"


class TextSummaryResponse(BaseModel):
    """Response model for text summarization"""
    original_length: int
    summary: str
    summary_length: int
    model: str


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract text content from PDF file using pdfplumber"""
    try:
        pdf_file = io.BytesIO(file_bytes)
        text_content = ""
        
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_content += page_text + "\n"
        
        if not text_content.strip():
            raise ValueError("No text could be extracted from the PDF file")
        
        return text_content
    except Exception as e:
        raise ValueError(f"Failed to extract text from PDF: {str(e)}")


def get_length_prompt(length: str) -> tuple:
    """Get length instructions based on preference"""
    prompts = {
        "short": ("Create a very brief summary in 2-3 sentences.", 100),
        "medium": ("Create a concise summary in one paragraph.", 200),
        "long": ("Create a detailed summary covering key points.", 400)
    }
    return prompts.get(length, prompts["medium"])


async def generate_summary(text: str, length: str = "medium") -> dict:
    """Generate summary using OpenAI API"""
    if not openai.api_key:
        raise HTTPException(
            status_code=500,
            detail="OpenAI API key not configured"
        )
    
    length_instruction, max_tokens = get_length_prompt(length)
    
    try:
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert at summarizing text concisely while preserving key information."
                },
                {
                    "role": "user",
                    "content": f"{length_instruction}\n\nPlease summarize the following text:\n\n{text}"
                }
            ],
            max_tokens=max_tokens,
            temperature=0.7
        )
        
        summary = response.choices[0].message.content
        
        return {
            "original_length": len(text.split()),
            "summary": summary,
            "summary_length": len(summary.split()),
            "model": response.model
        }
    except openai.APIError as e:
        raise HTTPException(
            status_code=503,
            detail=f"OpenAI API error: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating summary: {str(e)}"
        )


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "AI Text Summarizer API",
        "version": "1.0.0"
    }


@app.post("/api/summarize-text", response_model=TextSummaryResponse)
async def summarize_text(request: TextSummaryRequest):
    """
    Summarize text input using AI
    """
    if not request.text or not request.text.strip():
        raise HTTPException(
            status_code=400,
            detail="Text input is required"
        )
    
    if len(request.text) > 10000:
        raise HTTPException(
            status_code=400,
            detail="Text input exceeds maximum length of 10,000 characters"
        )
    
    result = await generate_summary(request.text, request.max_length)
    
    return TextSummaryResponse(**result)


@app.post("/api/summarize-pdf", response_model=TextSummaryResponse)
async def summarize_pdf(
    file: UploadFile = File(...),
    max_length: Optional[str] = Form("medium")
):
    """
    Extract text from PDF and summarize using AI
    """
    if not file.filename.endswith('.pdf'):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are accepted"
        )
    
    file_content = await file.read()
    
    if len(file_content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="PDF file exceeds maximum size of 10MB"
        )
    
    try:
        text_content = extract_text_from_pdf(file_content)
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    
    if len(text_content) > 10000:
        text_content = text_content[:10000] + "..."
    
    result = await generate_summary(text_content, max_length)
    
    return TextSummaryResponse(**result)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
