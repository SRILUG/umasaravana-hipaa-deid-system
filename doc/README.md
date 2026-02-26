🏥 HIPAA Medical De-Identification System

AI powered PHI detection and redaction system for healthcare documents using OCR and NLP.

📌 Overview

This project implements an automated HIPAA compliant de-identification system designed to process unstructured medical documents and generate a cleansed version suitable for research, analytics, or AI model training.

Healthcare records such as lab reports, discharge summaries, and clinical notes often contain Protected Health Information (PHI). This system identifies and removes sensitive identifiers while preserving the clinical meaning of the document.

The solution supports both digital and scanned medical files through an OCR powered pipeline combined with NLP based entity detection.

🚀 Features
Multi Format Document Support

PDF medical reports

Scanned PDFs

PNG and JPG images

Raw text documents

OCR Pipeline

Tesseract OCR for text extraction

Poppler utilities for PDF to image conversion

Supports scanned lab reports and prescriptions

PHI Detection

Using Microsoft Presidio Analyzer to detect HIPAA identifiers such as:

Person names

Phone numbers

Dates

Email addresses

Locations and addresses

Medical record numbers

Government IDs

URLs and contact details

De-Identification Methods

The system supports two anonymization approaches:

Placeholder redaction
Example: <PERSON>

Synthetic replacement
Example: Fake but realistic names and dates

This helps preserve clinical readability while removing identity.

Redaction Reporting

Each processed document returns a structured audit summary including:

Entity types detected

Count of occurrences

Redaction coverage

API Based Architecture

The backend is built using FastAPI and exposes endpoints for:

File upload

PHI detection

De-identified output generation

Redaction reporting

🧠 System Architecture

User Upload
↓
FastAPI Endpoint /deidentify
↓
Temporary File Storage
↓
PDF → Image Conversion (Poppler)
↓
OCR Text Extraction (Tesseract)
↓
PHI Detection (Presidio NLP)
↓
Redaction / Synthetic Replacement
↓
Structured JSON Response

🏗 Tech Stack

Backend Framework
FastAPI

Language
Python 3.11

OCR Engine
Tesseract OCR

PDF Processing
Poppler via pdf2image

NLP PHI Detection
Microsoft Presidio

Server
Uvicorn

Frontend
Lightweight HTML interface

📂 Project Structure
hipaa-deid-system/
│
├── backend/
│   ├── main.py
│   ├── ocr.py
│   ├── deidentify.py
│   ├── report.py
│   └── requirements.txt
│
├── frontend/
│   └── index.html
│
├── temp/
├── README.md
└── .env.example
⚙️ Installation and Local Setup
1. Clone Repository
git clone <repo-url>
cd hipaa-deid-system/backend
2. Create Virtual Environment
python -m venv venv
venv\Scripts\activate
3. Install Dependencies
pip install -r requirements.txt
🛠 System Dependencies
Install Tesseract OCR

Download and install Tesseract.

Update path inside ocr.py if required:

pytesseract.pytesseract.tesseract_cmd = r"C:\Path\To\tesseract.exe"
Install Poppler (Windows)

Download Poppler utilities and extract.

Update path inside ocr.py:

POPPLER_PATH = r"C:\Path\To\poppler\Library\bin"
▶️ Running the Application

From backend directory:

uvicorn main:app --reload

Open Swagger UI:

http://127.0.0.1:8000/docs
🌐 Frontend Usage

Open:

frontend/index.html

Upload a document to view:

Original extracted text

De-identified output

Displayed side by side.

📤 API Endpoint

POST /deidentify

Request: Multipart file upload

Response Example:

{
  "original_text": "...",
  "deidentified_text": "...",
  "report": {
    "PERSON": 2,
    "PHONE_NUMBER": 1,
    "DATE_TIME": 1
  }
}
🔍 Example Use Case

Input:

Patient Name John Smith
Phone 9876543210
Visited on 12/05/2024

Output:

Patient Name <PERSON>
Phone <PHONE_NUMBER>
Visited on <DATE_TIME>

🛡 HIPAA Compliance Approach

The system follows HIPAA Safe Harbor guidelines by identifying and removing:

Names

Geographic identifiers

Dates

Phone numbers

Email addresses

Record identifiers

Clinical data such as lab values and diagnoses are preserved.

📈 Design Decisions
Why Presidio

Prebuilt PHI recognizers

Healthcare entity support

Extensible detection rules

Why Tesseract and Poppler

Supports scanned records

Open source

Offline processing capable

Why FastAPI

High performance APIs

Auto generated documentation

Easy healthcare system integration

🐳 Docker Containerization (Planned Deployment Setup)

The system architecture is designed to support full containerization using Docker and Docker Compose.

Due to assignment time constraints, the current submission includes a local execution setup. However, the backend and OCR pipeline are fully compatible with containerized deployment.

Planned Dockerfile
FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    poppler-utils \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

COPY backend /app/backend
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
Planned Compose Orchestration
docker compose up --build
🚧 Limitations

OCR accuracy depends on scan quality

Handwritten text not supported

Over-redaction may occur for numeric values

Redacted PDF export not implemented

🔮 Future Enhancements

Confidence scoring for PHI detection

Highlighted redaction visualization

Downloadable redacted PDFs

Compliance analytics dashboard

Batch document processing

Handwriting OCR support

Full Docker production deployment

👨‍💻 Author

Developed as part of an AI/ML Engineer technical assessment focused on healthcare data privacy and HIPAA compliant document processing.