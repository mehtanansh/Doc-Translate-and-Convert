# IndicDocSummarizer - Getting Started Guide

Complete step-by-step guide to set up and run the full application (Frontend + Backend).

---

## Table of Contents

1. [System Requirements](#system-requirements)
2. [Quick Start (5 minutes)](#quick-start-5-minutes)
3. [Detailed Setup](#detailed-setup)
4. [Running the Application](#running-the-application)
5. [Testing](#testing)
6. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Hardware
- **RAM:** 4GB minimum, 8GB+ recommended
- **Disk:** 5GB+ free space (for models)
- **CPU:** Any modern processor

### Software
- **Python:** 3.8 or higher
- **Node.js:** 16.0 or higher (for frontend)
- **npm:** 8.0 or higher
- **Tesseract OCR:** Latest version
- **Git:** (optional, for cloning)

### Check Your Versions

```bash
# Check Python
python --version   # Should be 3.8+

# Check Node.js
node --version     # Should be 16.0+

# Check npm
npm --version      # Should be 8.0+
```

---

## Quick Start (5 minutes)

### Prerequisites
1. Install Tesseract on your system (see Backend README for instructions)
2. Navigate to project directory

### macOS/Linux Quick Start

```bash
# 1. Setup backend
cd backend
bash setup.sh

# 2. In new terminal, setup frontend
cd ../frontend
npm install

# 3. In new terminal, start backend
cd backend
source venv/bin/activate
uvicorn main:app --reload

# 4. In another terminal, start frontend
cd frontend
npm run dev

# 5. Open browser
# Frontend: http://localhost:5173
# Backend API: http://localhost:8000/docs
```

### Windows Quick Start

```bash
# 1. Setup backend
cd backend
setup.bat

# 2. In new terminal, setup frontend
cd ../frontend
npm install

# 3. In new terminal, start backend
cd backend
venv\Scripts\activate
uvicorn main:app --reload

# 4. In another terminal, start frontend
cd frontend
npm run dev

# 5. Open browser
# Frontend: http://localhost:5173
# Backend API: http://localhost:8000/docs
```

---

## Detailed Setup

### Step 1: Install System Dependencies

#### macOS
```bash
# Install Tesseract
brew install tesseract

# (Optional) Install Poppler for PDF optimization
brew install poppler
```

#### Ubuntu/Debian
```bash
# Install Tesseract
sudo apt-get update
sudo apt-get install tesseract-ocr

# (Optional) Install Poppler
sudo apt-get install poppler-utils
```

#### Windows
1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run installer (keep default installation path)
3. Verify installation: `tesseract --version`

### Step 2: Clone/Navigate to Project

```bash
# Navigate to project directory
cd /Users/anshmehta/Chetan\ Project

# Verify structure
ls -la  # Should show: frontend, backend, SPEC.md, etc.
```

### Step 3: Setup Backend

#### Option A: Automatic Setup (Recommended)

```bash
cd backend

# macOS/Linux
bash setup.sh

# Windows
setup.bat
```

#### Option B: Manual Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
```

### Step 4: Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Verify installation
npm list react react-dom  # Should show versions
```

---

## Running the Application

### Terminal 1: Backend

```bash
cd backend

# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# Start server
uvicorn main:app --reload

# Success output:
# INFO:     Uvicorn running on http://127.0.0.1:8000
# INFO:     Application startup complete
```

The first run will download models (~2GB), which takes 2-5 minutes.

### Terminal 2: Frontend

```bash
cd frontend

# Start development server
npm run dev

# Success output:
# VITE v5.0.0  ready in 1234 ms
# ➜  Local:   http://localhost:5173/
```

### Verify Both Are Running

#### Terminal 3: Check Status

```bash
# Backend health
curl http://localhost:8000/health

# Frontend
open http://localhost:5173  # macOS
# or
xdg-open http://localhost:5173  # Linux
# or
start http://localhost:5173  # Windows
```

---

## Testing

### Method 1: Using Frontend UI

1. Open http://localhost:5173
2. Click "View Demo Results" to see the UI
3. Click "Back to Upload"
4. Click "Choose File"
5. Select a PDF or image
6. Click "Summarize"
7. Wait for results (first request will download models)

### Method 2: Using curl (Backend Direct)

#### Test 1: Health Check
```bash
curl http://localhost:8000/health
```

Expected output:
```json
{"status":"healthy","service":"IndicDocSummarizer","version":"1.0.0"}
```

#### Test 2: API Info
```bash
curl http://localhost:8000/
```

#### Test 3: Summarize English Document
```bash
curl -X POST "http://localhost:8000/summarize" \
  -F "file=@/path/to/english_document.pdf"
```

#### Test 4: Summarize Hindi Document
```bash
curl -X POST "http://localhost:8000/summarize" \
  -F "file=@/path/to/hindi_document.pdf"
```

### Method 3: Using Interactive API Docs

1. Open http://localhost:8000/docs
2. Expand "/summarize" endpoint
3. Click "Try it out"
4. Click "Choose File"
5. Select a document
6. Click "Execute"
7. View response

### Method 4: Using Python

```python
import requests

# Test file
file_path = "path/to/document.pdf"

# Upload
with open(file_path, 'rb') as f:
    response = requests.post(
        "http://localhost:8000/summarize",
        files={'file': f}
    )

# Check result
if response.status_code == 200:
    result = response.json()
    print(f"Language: {result['detected_language']}")
    print(f"Summary: {result['summary']}")
else:
    print(f"Error: {response.json()}")
```

---

## Project Structure

```
Chetan Project/
│
├── frontend/                          # React + Vite frontend
│   ├── src/
│   │   ├── App.jsx                   # Main app component
│   │   ├── App.css                   # App styles
│   │   ├── main.jsx                  # React entry
│   │   ├── index.css                 # Global styles
│   │   └── components/
│   │       ├── FileUpload.jsx        # File upload
│   │       ├── FileUpload.css
│   │       ├── ResultDisplay.jsx     # Results display
│   │       └── ResultDisplay.css
│   ├── index.html
│   ├── vite.config.js
│   ├── package.json
│   ├── README.md
│   └── .gitignore
│
├── backend/                           # FastAPI backend
│   ├── main.py                       # FastAPI app
│   ├── services/
│   │   ├── __init__.py
│   │   ├── extractor.py              # Text extraction
│   │   └── summarizer.py             # Translation & summarization
│   ├── requirements.txt
│   ├── setup.sh                      # Auto-setup (macOS/Linux)
│   ├── setup.bat                     # Auto-setup (Windows)
│   ├── README.md
│   └── .gitignore
│
├── SPEC.md                           # Project specification
├── FRONTEND_SETUP.md                 # Frontend setup guide
└── GETTING_STARTED.md               # This file
```

---

## Ports Used

| Service | Port | URL |
|---------|------|-----|
| Frontend | 5173 | http://localhost:5173 |
| Backend API | 8000 | http://localhost:8000 |
| API Docs | 8000 | http://localhost:8000/docs |

If ports are in use, change them:

```bash
# Frontend (different port)
npm run dev -- --port 3000

# Backend (different port)
uvicorn main:app --reload --port 8001
```

Then update frontend API call in `frontend/src/App.jsx`:
```javascript
const response = await fetch('http://localhost:8001/summarize', {
```

---

## Troubleshooting

### "Module not found" Error

```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Or
npm install
```

### "Port already in use"

```bash
# Find what's using the port
lsof -i :8000      # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Or use different port (see "Ports Used" section above)
```

### "Tesseract not found"

```bash
# macOS
brew install tesseract

# Ubuntu
sudo apt-get install tesseract-ocr

# Windows
# Download from https://github.com/UB-Mannheim/tesseract/wiki
```

### "Models downloading forever"

- Normal first run takes 2-5 minutes
- Total model size: ~2GB
- Check internet connection
- Models are cached after first download

### "CORS error" from frontend

Make sure:
- Backend is running on http://localhost:8000
- Frontend is running on http://localhost:5173
- Check browser console for exact error

### "Memory error" or "out of memory"

- Close other applications
- Backend will automatically use CPU (slower but works)
- Summarization may take 10-30 seconds on CPU

### Models not loading

```bash
# Test model download
python -c "
from transformers import pipeline
pipeline('translation_hi_to_en', model='Helsinki-NLP/opus-mt-hi-en')
pipeline('summarization', model='facebook/bart-large-cnn')
print('Models OK!')
"
```

---

## Performance Notes

### First Request Time
- **First request:** 2-5 minutes (downloads models, ~2GB)
- **Subsequent requests:** 10-30 seconds (processing only)

### Processing Breakdown (CPU)
- Upload validation: <100ms
- Text extraction: 100ms - 500ms
- Language detection: <50ms
- Translation (if needed): 2-5 seconds
- Summarization: 5-20 seconds
- **Total typical:** 10-30 seconds

### Optimization Tips
1. Use GPU if available (see backend README)
2. Smaller documents = faster processing
3. Models cache locally after first download
4. Multiple documents can be processed sequentially

---

## Next Steps

1. ✅ Backend setup
2. ✅ Frontend setup
3. ✅ Both services running
4. 🔄 Full end-to-end testing
5. 📝 Uploading real documents
6. 🚀 Production deployment (optional)

---

## Additional Resources

- **Frontend README:** `/Users/anshmehta/Chetan Project/frontend/README.md`
- **Backend README:** `/Users/anshmehta/Chetan Project/backend/README.md`
- **Project Spec:** `/Users/anshmehta/Chetan Project/SPEC.md`
- **Tesseract Wiki:** https://github.com/UB-Mannheim/tesseract/wiki
- **FastAPI Docs:** https://fastapi.tiangolo.com
- **React Docs:** https://react.dev

---

## Support

If you encounter any issues:

1. Check the troubleshooting section above
2. Review the README files (frontend, backend)
3. Check application logs in terminal
4. Try the interactive API docs at http://localhost:8000/docs

---

**Guide Version:** 1.0  
**Last Updated:** February 25, 2026  
**Status:** Complete System Ready
