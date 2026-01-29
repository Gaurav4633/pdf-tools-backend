# PDF Tools Backend

A production-ready PDF tools backend using Python Flask.

## Features
- **PDF Tools**: Merge, Split, Compress, Rotate
- **Conversions**: Office to PDF, PDF to Word/Excel/PPT

## Architecture
- **API Layer**: `app/api` - Routing and validation only.
- **Service Layer**: `app/services` - Business logic and external tool calls.
- **Utils Layer**: `app/utils` - File handling, cleanup, validation.

## Prerequisites
- Docker (recommended)
- Python 3.10+
- LibreOffice (headless)
- Ghostscript
- Camelot dependencies (OpenCV)

## Setup & Run (Docker)
1. Build the image:
   ```bash
   docker build -t pdf-tools .
   ```
2. Run the container:
   ```bash
   docker run -p 5000:5000 pdf-tools
   ```

## Setup & Run (Local)
1. Install system dependencies (LibreOffice, Ghostscript).
2. Create venv and install requirements:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   python run.py
   ```

## API Endpoints
- `/api/pdf/merge` (POST)
- `/api/pdf/split` (POST)
- `/api/pdf/compress` (POST)
- `/api/pdf/rotate` (POST)
- `/api/convert/word-to-pdf` (POST)
- `/api/convert/pdf-to-word` (POST)
- `/api/convert/pdf-to-excel` (POST) - *Intelligent detection of tables*
# pdf-tools-backend
# pdf-tools-backend
# pdf-tools-backend
