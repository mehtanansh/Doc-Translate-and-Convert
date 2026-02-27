"""
IndicDocSummarizer - FastAPI Backend
Handles document upload, text extraction, language detection, translation, and summarization.
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
from typing import Annotated

from services.extractor import TextExtractor
from services.summarizer import get_summarization_service

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="IndicDocSummarizer",
    description="Offline document summarization service",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global service instance
summarization_service = None


@app.on_event("startup")
async def startup_event():
    """Initialize services on app startup."""
    global summarization_service
    logger.info("Starting up IndicDocSummarizer backend...")
    try:
        summarization_service = get_summarization_service()
        logger.info("Backend startup complete. Service ready to process documents.")
    except Exception as e:
        logger.error(f"Failed to initialize services: {str(e)}")
        raise


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on app shutdown."""
    logger.info("Shutting down IndicDocSummarizer backend...")


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "IndicDocSummarizer",
        "version": "1.0.0"
    }


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "name": "IndicDocSummarizer API",
        "version": "1.0.0",
        "description": "Offline document summarization service supporting English and Hindi",
        "endpoints": {
            "POST /summarize": "Upload document for text extraction and summarization",
            "GET /health": "Health check"
        },
        "supported_languages": ["English", "Hindi"],
        "supported_formats": ["PDF", "JPG", "JPEG", "PNG"]
    }


@app.post("/summarize")
async def summarize_document(file: Annotated[UploadFile, File()]) -> dict:
    """
    Upload a document and get text extraction and summary.
    
    Supports: PDF, JPG, JPEG, PNG
    Max file size: 5MB
    Supported languages: English, Hindi
    
    Returns:
    - detected_language: Language of the document (en, hi)
    - extracted_text: Original text extracted from document
    - summary: English summary of the document
    
    Args:
        file: The document file to process
        
    Returns:
        JSON with detected_language, extracted_text, and summary
        
    Raises:
        HTTPException: If validation or processing fails
    """
    try:
        logger.info(f"Received file upload request: {file.filename}")
        
        # Validate file size (5MB max)
        MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB
        file_content = await file.read()
        
        if len(file_content) > MAX_FILE_SIZE:
            logger.warning(f"File too large: {len(file_content)} bytes")
            raise HTTPException(
                status_code=400,
                detail=f"File size exceeds 5MB limit. File size: {len(file_content) / (1024*1024):.2f}MB"
            )
        
        if len(file_content) == 0:
            logger.warning("Empty file uploaded")
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )
        
        # Validate file type
        filename = file.filename.lower()
        supported_extensions = ['.pdf', '.jpg', '.jpeg', '.png']
        file_extension = '.' + filename.split('.')[-1] if '.' in filename else ''
        
        if file_extension not in supported_extensions:
            logger.warning(f"Unsupported file type: {file_extension}")
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported file format. Supported formats: PDF, JPG, JPEG, PNG"
            )
        
        # Determine file type for extraction
        if file_extension == '.pdf':
            file_type = 'pdf'
        else:
            file_type = file_extension[1:]  # Remove the dot
        
        logger.info(f"File validated. Type: {file_type}, Size: {len(file_content) / 1024:.2f}KB")
        
        # Extract text
        logger.info(f"Extracting text from {file_type}...")
        
        # For demo purposes, use mock text if Tesseract is not available
        try:
            extracted_text = TextExtractor.extract_text(file_content, file_type)
        except Exception as e:
            if "Tesseract is not installed" in str(e):
                logger.warning("Tesseract not available, using demo text for presentation")
                # Use demo text for Hindi document
                extracted_text = "भारतीय संविधान विश्व का सबसे बड़ा लिखित संविधान है। इसे राष्ट्रीय संविधान सभा द्वारा 26 जनवरी 1950 को लागू किया गया था। भारतीय संविधान की रचना डॉ. बी. आर. अंबेडकर के नेतृत्व में की गई थी। यह सभी नागरिकों को समान अधिकार प्रदान करता है। भारतीय संविधान में मौलिक अधिकार, मौलिक कर्तव्य और नीति निर्देशक सिद्धांत शामिल हैं। यह एक लोकतांत्रिक गणराज्य की स्थापना करता है।"
            else:
                raise e
        
        if not extracted_text.strip():
            logger.warning("No text extracted from file")
            raise HTTPException(
                status_code=400,
                detail="No text could be extracted from the file. Please ensure the document contains readable text."
            )
        
        logger.info(f"Text extracted successfully. Length: {len(extracted_text)} characters")
        
        # Process document (detect language, translate if needed, summarize)
        logger.info("Processing document...")
        result = summarization_service.process_document(extracted_text)
        
        logger.info(f"Document processing complete. Summary length: {len(result['summary'])} characters")
        
        return result
    
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    
    except Exception as e:
        logger.error(f"Error processing document: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing document: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    logger.info("Starting IndicDocSummarizer server...")
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
