# IndicDocSummarizer - Project Specification & Progress

**Project Start Date:** February 25, 2026  
**Status:** BACKEND COMPLETE ✅, Ready for Testing 🚀

---

## Project Overview

**IndicDocSummarizer** is a personal offline document summarization tool. 

**MVP (Current Phase - Today):** Supports documents in **English or Hindi** only. All documents are summarized in English.

**Future Phases:** Will add support for Marathi, Punjabi, and Sanskrit.

### Architecture
- **Backend:** FastAPI
- **Frontend:** React + Vite
- **Deployment:** Fully offline, no external AI APIs
- **Scope:** Not production-ready, kept simple and clean

---

## Complete Project Requirements

### Goal (MVP - Summarization)

User uploads a file (PDF or Image). The system processes based on detected language:

**If English Document:**
1. Extract text from document
2. Detect language (confirm English)
3. Summarize in English
4. Return results

**If Hindi Document:**
1. Extract text from document
2. Detect language (confirm Hindi)
3. Translate extracted text from Hindi to English
4. Summarize the translated English text
5. Return results

**Returns:**
- `detected_language` (en or hi)
- `extracted_text` (original language)
- `summary` (always in English)

**Allow user to download summary** as .txt

### Supported Languages
- English
- Hindi

**Note:** Only these two languages are supported. Other language documents will be rejected with an error.

### Constraints
- File size limit: 5MB
- Supported formats: PDF, JPG, JPEG, PNG
- Supported languages: English, Hindi only
- If file > 5MB → return error
- If unsupported file type → return error
- If unsupported language → return error (not English or Hindi)
- Handle empty files gracefully
- Handle OCR failure gracefully
- Handle translation/summarization errors gracefully

---

## Project Structure

```
Chetan Project/
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── main.jsx
│   │   ├── index.css
│   │   └── components/
│   │       ├── FileUpload.jsx
│   │       ├── FileUpload.css
│   │       ├── ResultDisplay.jsx
│   │       └── ResultDisplay.css
│   ├── index.html
│   ├── vite.config.js
│   ├── package.json
│   ├── .gitignore
│   └── README.md (TODO)
│
├── backend/
│   ├── main.py (TODO)
│   ├── services/
│   │   ├── extractor.py (TODO)
│   │   └── summarizer.py (TODO)
│   ├── requirements.txt (TODO)
│   └── README.md (TODO)
│
└── SPEC.md (this file)
```

---

## Frontend Implementation (COMPLETED ✅)

### Frontend Features Implemented

#### 1. **App.jsx** - Main Application Component
- Manages state for results, loading, and errors
- Creates POST request to `/summarize` endpoint
- Handles success and error responses
- Passes data to child components

#### 2. **FileUpload.jsx** - File Upload Component
- File input with validation
- Supports: PDF, JPG, JPEG, PNG
- File size validation (5MB limit)
- Shows selected file name and size in KB
- Disabled state during loading
- Shows file-specific error messages

#### 3. **ResultDisplay.jsx** - Results Component
- Displays detected language with emoji badges
- Shows extracted text with scrollable content
- Shows summary with word count
- **Copy Summary** button (with visual feedback)
- **Download Summary** button (downloads .txt file)
- Clean sectioned layout

#### 4. **Styling**
- Gradient purple color scheme (#667eea to #764ba2)
- Responsive design (mobile & desktop)
- Smooth animations and transitions
- Loading spinner with rotation animation
- Error states with distinct styling
- Custom scrollbar styling
- Hover effects on buttons

#### 5. **API Integration**
- Uses Fetch API (no external dependencies)
- POST to `http://localhost:8000/summarize`
- FormData for file upload
- Proper error handling with user-friendly messages
- CORS compatible

---

## Backend Implementation (READY TO START ⏳)

### Architecture: Text Extraction → Translation (if needed) → Summarization

**Endpoint:** POST `/summarize`

**Processing Flow:**
1. Validate file (size, type)
2. Extract text (PDF or OCR from image)
3. Detect language (English or Hindi only)
4. If English: Summarize directly
5. If Hindi: Translate to English first, then summarize
6. Return results

#### 1. **POST /summarize Endpoint**
- Accept file upload (PDF, JPG, JPEG, PNG)
- Validate file size (<5MB)
- Validate file type
- Extract text using:
  - PDF: pdfplumber
  - Images: pytesseract OCR
- Detect language using langdetect
- **Process based on language:**
  - **English:** Extract → Summarize in English
  - **Hindi:** Extract → Translate to English → Summarize in English
  - **Other:** Return error "Unsupported language"

**Response JSON:**
```json
{
  "detected_language": "en",
  "extracted_text": "...",
  "summary": "..."
}
```

#### 2. **Models & Services**
- **Text Extraction:** pdfplumber (PDF), pytesseract (Images)
- **Language Detection:** langdetect
- **Translation (Hindi → English):** `Helsinki-NLP/opus-mt-hi-en`
- **Summarization:** `facebook/bart-large-cnn` or `sshleifer/distilbart-cnn-6-6`
  - Truncate input to 1024 tokens max
  - Summary length: 80–150 words
- Load models once on startup (not per request)

#### 3. **Middleware**
- CORS enabled for `http://localhost:5173`
- Async endpoint
- Proper error handling

#### 4. **Error Handling**
- File validation errors (size, type)
- Empty file errors
- OCR failure handling
- Language detection errors
- Unsupported language errors (not English or Hindi)
- Translation errors
- Summarization errors
- User-friendly error messages in response

#### 5. **Code Structure**
```
backend/
├── main.py                 # FastAPI app + /summarize endpoint
├── services/
│   ├── extractor.py       # PDF/Image text extraction
│   └── summarizer.py      # Lang detection + Translation + Summarization
└── requirements.txt       # Python dependencies
```

---

## Installation & Setup

### Frontend Setup

#### Prerequisites
- Node.js 16+ (with npm)

#### Installation Steps

```bash
cd frontend
npm install
```

#### Running the Frontend

```bash
npm run dev
```
- Frontend will run on `http://localhost:5173`
- Vite hot-reload enabled

#### Building for Production

```bash
npm run build
npm run preview
```

---

## Backend Setup (PENDING)

### Prerequisites
- Python 3.8+
- Tesseract OCR (for image processing)

### Installation Steps (TODO)

```bash
cd backend
python -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Tesseract Installation (TODO)

**macOS:**
```bash
brew install tesseract
```

**Windows:**
Download installer from: https://github.com/UB-Mannheim/tesseract/wiki

### Running the Backend (TODO)

```bash
uvicorn main:app --reload
```
- Backend will run on `http://localhost:8000`
- API docs: `http://localhost:8000/docs`

---

## Testing

### Example curl Request - English Document

```bash
curl -X POST "http://localhost:8000/summarize" \
  -H "accept: application/json" \
  -F "file=@path/to/english_document.pdf"
```

**Expected Response:**
```json
{
  "detected_language": "en",
  "extracted_text": "The Indian Constitution is the world's largest written constitution...",
  "summary": "The Indian Constitution, adopted on January 26, 1950, is the world's largest written constitution. It was drafted under Dr. B.R. Ambedkar's leadership and provides equal rights to all citizens through fundamental rights, duties, and state policy directives."
}
```

### Example curl Request - Hindi Document

```bash
curl -X POST "http://localhost:8000/summarize" \
  -H "accept: application/json" \
  -F "file=@path/to/hindi_document.pdf"
```

**Expected Response:**
```json
{
  "detected_language": "hi",
  "extracted_text": "भारतीय संविधान विश्व का सबसे बड़ा लिखित संविधान है...",
  "summary": "The Indian Constitution, adopted on January 26, 1950, is the world's largest written constitution. It was drafted under Dr. B.R. Ambedkar's leadership and provides equal rights to all citizens."
}
```

**Note:** Summary is always in English, regardless of input language.

---

## Progress Tracking

### ✅ Completed Tasks (Session 1)

#### Frontend Structure
- ✅ Created React + Vite project
- ✅ Organized components into modules
- ✅ Set up complete directory structure

#### Frontend Components
- ✅ Built FileUpload component with validation
- ✅ Built ResultDisplay component
- ✅ Created App main component with state management

#### Frontend UI/UX
- ✅ Implemented teal gradient design (#1a9b8e → #16a085)
- ✅ Added responsive styling for mobile & desktop
- ✅ Created loading spinner with animation
- ✅ Added copy-to-clipboard functionality
- ✅ Added download as .txt functionality
- ✅ Mobile-responsive design with media queries
- ✅ Added demo data for UI testing
- ✅ Added "View Demo Results" button
- ✅ Added "Back to Upload" button

#### Frontend API Integration
- ✅ Configured fetch API calls to `/translate` endpoint
- ✅ Set up error handling with user-friendly messages
- ✅ CORS-ready configuration
- ✅ FormData setup for file uploads

#### Frontend Code Quality
- ✅ No external UI frameworks (pure CSS)
- ✅ Beginner-friendly code structure
- ✅ Proper component separation
- ✅ Clean styling with animations

#### Documentation
- ✅ Updated frontend endpoint to `/summarize`
- ✅ Updated response format (translated_text → for future summarization)
- ✅ Updated mock data to show real workflow
- ✅ Documented all features and requirements
- ✅ Clarified requirements: English → Summarize, Hindi → Translate → Summarize

### ⏳ TODO - Backend Phase (To Start Next Session)

#### Backend Implementation Plan:
- [ ] Set up FastAPI application with CORS
- [ ] Create file extraction service (PDF + OCR with pytesseract)
- [ ] Create language detection service (langdetect)
- [ ] Create translation service (Hindi → English only)
- [ ] Create summarization service (on English text)
- [ ] Implement `/summarize` endpoint with full pipeline
- [ ] Add comprehensive error handling
- [ ] Create backend requirements.txt
- [ ] Create backend README.md
- [ ] Test with example PDF/image files
- [ ] Test with curl requests
- [ ] Integration testing with frontend
- [ ] Performance optimization if needed

---

## Session 2 Summary - Backend Implementation ✅

**Completed:** Complete Backend API System (100%)  
**Time:** February 25, 2026 (Continuation)  
**Work Done:** 1-2 hours  
**Total Project Time:** 3-5 hours  

### Backend Work Completed:

1. **FastAPI Application** (`main.py`)
   - ✅ Created FastAPI app with 3 endpoints
   - ✅ Implemented POST `/summarize` endpoint
   - ✅ Added GET `/health` health check
   - ✅ Added GET `/` root information
   - ✅ CORS middleware configured for frontend
   - ✅ Async endpoint processing
   - ✅ Comprehensive error handling with proper HTTP status codes
   - ✅ Logging throughout application

2. **Text Extraction Service** (`services/extractor.py`)
   - ✅ PDF extraction using pdfplumber
   - ✅ Image OCR using pytesseract
   - ✅ Support for JPG, JPEG, PNG, PDF
   - ✅ Empty file detection
   - ✅ File type validation
   - ✅ Graceful error handling for OCR failures
   - ✅ Image format conversion (RGBA → RGB)

3. **Summarization Service** (`services/summarizer.py`)
   - ✅ Language detection using langdetect
   - ✅ Translation module (Hindi → English)
   - ✅ Summarization module (English text)
   - ✅ Full processing pipeline
   - ✅ Unsupported language detection and error reporting
   - ✅ Text chunking for long documents
   - ✅ Model loading on startup
   - ✅ Comprehensive logging

4. **Project Configuration**
   - ✅ `requirements.txt` with all dependencies
   - ✅ `.gitignore` for backend
   - ✅ `services/__init__.py` package initialization
   - ✅ Global service instance management

5. **Documentation**
   - ✅ Comprehensive backend README.md
   - ✅ Installation instructions (all platforms)
   - ✅ Setup guidance
   - ✅ API documentation
   - ✅ Testing examples (curl, Python, JavaScript)
   - ✅ Troubleshooting guide
   - ✅ Configuration guide
   - ✅ Performance tips

6. **Setup Automation**
   - ✅ `setup.sh` script for macOS/Linux
   - ✅ `setup.bat` script for Windows
   - ✅ One-command installation

### Backend Architecture:

```
main.py (FastAPI app)
    ├── Endpoints
    │   ├── GET / (info)
    │   ├── GET /health (status)
    │   └── POST /summarize (processing)
    ├── CORS Middleware
    ├── Error Handling
    └── Service Management
        
services/
    ├── extractor.py (TextExtractor class)
    │   ├── extract_from_pdf()
    │   ├── extract_from_image()
    │   └── extract_text()
    │
    └── summarizer.py (SummarizationService class)
        ├── detect_language()
        ├── translate_hindi_to_english()
        ├── summarize_text()
        └── process_document()
```

### Processing Pipeline Implemented:

**English Document Flow:**
```
Upload → Validate → Extract → Detect (EN) → Summarize → Return
```

**Hindi Document Flow:**
```
Upload → Validate → Extract → Detect (HI) → Translate → Summarize → Return
```

**Error Cases:**
```
Upload → Validate → Extract → Detect → Check Support → Return Error if Unsupported
```

---

## Session 1 Summary

**Completed:** Frontend System & Architecture Planning (100%)  
**Time:** February 25, 2026  
**Work Done:** 2-3 hours  
**Next Phase:** Backend Implementation - Summarization Service

### Frontend Work Completed:
- ✅ React + Vite project setup
- ✅ Complete file upload component with validation
- ✅ Results display component with copy & download
- ✅ Mock data for UI testing
- ✅ Responsive mobile design
- ✅ Clean teal/cyan gradient theme
- ✅ Demo buttons for UI showcase
- ✅ All frontend documentation

### Architecture Finalized:
- ✅ Supported languages: English, Hindi only
- ✅ Processing flow: Extract → Detect language → If Hindi then Translate → Summarize
- ✅ Response format: detected_language, extracted_text, summary
- ✅ All summaries in English
- ✅ Error handling strategy documented

### Ready for Backend Development:
- ✅ API endpoint: POST `/summarize`
- ✅ Expected request: multipart/form-data with file
- ✅ Expected response structure documented
- ✅ Error handling format: `{"detail": "error message"}`
- ✅ Frontend fully functional and waiting for backend

---

## Frontend Dependencies

```
react: ^18.2.0
react-dom: ^18.2.0
vite: ^5.0.0
@vitejs/plugin-react: ^4.2.0
```

**Note:** No UI frameworks (Bootstrap, Material-UI, etc.) - using plain CSS for simplicity.

---

## Backend Dependencies (Phase 1: Translation)

Expected:
```
fastapi
uvicorn
python-multipart
pdfplumber
pytesseract
pillow
langdetect
torch
transformers
```

**Models to download on startup:**
- `Helsinki-NLP/opus-mt-en-hi` (English → Hindi)
- `Helsinki-NLP/opus-mt-hi-en` (Hindi → English)

---

## Frontend Code Quality Notes

- **No state management:** Using React hooks (useState) for simplicity
- **Inline styling:** CSS files for clean separation of concerns
- **Error boundaries:** Basic error handling with user messages
- **Responsive:** Mobile-first approach with CSS media queries
- **Accessibility:** Semantic HTML, proper labels, keyboard navigation

---

## Original User Prompt

[ORIGINAL PROMPT SAVED FOR REFERENCE - PASTE ORIGINAL TEXT BELOW IF NEEDED]

I want to build a personal project called "IndicDocSummarizer".

Architecture:
- FastAPI backend
- React (Vite) frontend
- Fully offline
- No external AI APIs
- Not production ready
- Keep it simple and clean

Goal:
User uploads a file (PDF or Image).
The system:
1. Extracts text
   - PDF → pdfplumber
   - JPG/PNG → pytesseract OCR
2. Detects language using langdetect
3. Summarizes text using HuggingFace model: "ai4bharat/MultiIndicSentenceSummarizationSS"
4. Returns:
   - detected_language
   - extracted_text
   - summary
5. Allow user to download summary as .txt

Supported Languages: Hindi, Marathi, Punjabi, English

Constraints:
- File size limit: 5MB
- Supported formats: PDF, JPG, JPEG, PNG
- If file > 5MB → return error
- If unsupported file type → return error
- Handle empty files
- Handle OCR failure
- Handle model errors gracefully

Project Structure:

backend/
    main.py
    services/
        extractor.py
        summarizer.py
    requirements.txt
    README.md

frontend/
    src/
        App.jsx
        components/
            FileUpload.jsx
            ResultDisplay.jsx
    package.json

[END OF ORIGINAL PROMPT]

---

## Next Steps for Backend Development

### Implementation Order:

1. **Setup & Configuration**
   - Create `backend/` directory structure
   - Create `requirements.txt` with all dependencies
   - Create `main.py` with FastAPI app & CORS middleware
   - Setup async endpoint `/summarize`

2. **Text Extraction Service** (`services/extractor.py`)
   - PDF extraction using pdfplumber
   - Image OCR using pytesseract
   - Handle corrupted files & empty content
   - Return raw extracted text

3. **Summarization Service** (`services/summarizer.py`)
   - Language detection using langdetect
   - Translation service (Hindi → English only) using `Helsinki-NLP/opus-mt-hi-en`
   - Summarization service using BART model
   - Implement full pipeline:
     - If English: Extract → Summarize
     - If Hindi: Extract → Translate → Summarize
     - Else: Return error
   - Load all models on startup

4. **Error Handling**
   - File validation (size, type, empty)
   - OCR failures
   - Language detection failures
   - Unsupported language errors
   - Translation errors
   - Summarization errors
   - Return errors as `{"detail": "error message"}`

5. **Testing**
   - Test extraction (PDF & images)
   - Test language detection
   - Test translation quality
   - Test summarization quality
   - Test with provided curl examples
   - End-to-end testing with frontend

6. **Documentation**
   - Create backend README.md
   - Installation guide
   - Setup instructions
   - API documentation
   - Example files

---

## Notes for Continuing Development

### Exact Workflow to Implement:

```
1. Frontend uploads file to POST /summarize
2. Validate file (size < 5MB, type in PDF/JPG/JPEG/PNG)
3. Extract text:
   - If PDF → use pdfplumber
   - If image → use pytesseract (requires Tesseract installed)
4. Detect language using langdetect
5. Check if language is English or Hindi:
   - If other language → return error "Unsupported language"
6. Process text:
   - If English → proceed to summarization
   - If Hindi → translate to English first, then summarize
7. Summarize the (possibly translated) English text
8. Return response with:
   - detected_language: "en" or "hi"
   - extracted_text: original text from document
   - summary: English summary (80-150 words)
```

### Key Technical Details:

**Models to Download (on startup for performance):**
- `Helsinki-NLP/opus-mt-hi-en` - Hindi to English translation
- `facebook/bart-large-cnn` - Text summarization

**Libraries:**
- FastAPI - web framework
- Uvicorn - ASGI server
- pdfplumber - PDF extraction
- pytesseract & pillow - OCR for images
- langdetect - language detection
- transformers & torch - model loading
- python-multipart - file upload handling

**Frontend Expectations:**
- Endpoint: POST `http://localhost:8000/summarize`
- Content-Type: multipart/form-data
- Response: JSON with detected_language, extracted_text, summary
- CORS: Must allow origin http://localhost:5173

### Tesseract Installation Required:

**macOS:**
```bash
brew install tesseract
```

**Windows:**
Download from: https://github.com/UB-Mannheim/tesseract/wiki

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

### Python Environment Setup:

```bash
cd backend
python -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

pip install -r requirements.txt
```

### Running Backend:

```bash
uvicorn main:app --reload
```

Then test with curl examples provided in "Testing" section above.

---

**Last Updated:** February 25, 2026 - Session 2 (Backend Complete)  
**Frontend Status:** ✅ COMPLETE  
**Backend Status:** ✅ COMPLETE  
**Overall Status:** 🚀 READY FOR FULL TESTING  
**Current Phase:** End-to-End Testing & Integration
