#!/bin/bash
# Backend setup script for IndicDocSummarizer
# This script automates the installation process

set -e  # Exit on error

echo "========================================="
echo "IndicDocSummarizer - Backend Setup"
echo "========================================="
echo ""

# Check Python version
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.8 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo "✅ Python $PYTHON_VERSION found"
echo ""

# Check Tesseract installation
echo "Checking Tesseract installation..."
if ! command -v tesseract &> /dev/null; then
    echo "❌ Tesseract not found."
    echo ""
    echo "Please install Tesseract:"
    echo "  macOS:   brew install tesseract"
    echo "  Linux:   sudo apt-get install tesseract-ocr"
    echo "  Windows: https://github.com/UB-Mannheim/tesseract/wiki"
    echo ""
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    TESSERACT_VERSION=$(tesseract --version 2>/dev/null | head -1)
    echo "✅ $TESSERACT_VERSION found"
fi
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "✅ Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✅ Virtual environment activated"
echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip --quiet
echo "✅ pip upgraded"
echo ""

# Install requirements
echo "Installing Python dependencies..."
echo "(This may take 5-15 minutes on first installation)"
pip install -r requirements.txt
echo "✅ Dependencies installed"
echo ""

# Check if models need to be downloaded
echo "Downloading required models..."
echo "(This will happen automatically on first API request)"
echo "To pre-download models, you can run:"
echo "  python -c \"from transformers import pipeline; pipeline('translation_hi_to_en', model='Helsinki-NLP/opus-mt-hi-en'); pipeline('summarization', model='facebook/bart-large-cnn')\""
echo ""

echo "========================================="
echo "✅ Backend setup complete!"
echo "========================================="
echo ""
echo "Next steps:"
echo "1. Run the backend server:"
echo "   uvicorn main:app --reload"
echo ""
echo "2. Open API documentation:"
echo "   http://localhost:8000/docs"
echo ""
echo "3. Test the API:"
echo "   curl http://localhost:8000/health"
echo ""
