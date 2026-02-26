HIPAA De-Identification System
Overview

This project is an AI-powered system designed to automatically detect and remove Protected Health Information (PHI) from healthcare documents. The objective was to build a functional prototype that can process medical records and generate a de-identified version suitable for research, analytics, or AI model training while aligning with HIPAA Safe Harbor compliance principles.

Healthcare organizations work with large volumes of unstructured data such as lab reports, discharge summaries, prescriptions, and scanned clinical notes. These documents often contain sensitive identifiers including patient names, contact information, dates, and medical record numbers. This system addresses that challenge by combining OCR and NLP to automate PHI detection and redaction.

Key Capabilities
Multi-Format Document Support

The system can process:

PDF documents (both digital and scanned)

Image files such as PNG and JPG

Raw text input

This ensures compatibility with real-world hospital and diagnostic workflows.

OCR Processing Pipeline

To handle scanned medical documents, the system integrates an OCR layer:

Tesseract OCR is used to extract text from images.

Poppler (via pdf2image) converts PDFs into images before OCR processing.

This allows the platform to read handwritten or scanned reports where text is not digitally embedded.

PHI Detection Engine

PHI detection is implemented using Microsoft Presidio, an NLP-based entity recognition framework.

The system identifies entities such as:

Person names

Geographic locations

Phone numbers

Dates and timestamps

Email addresses

Identification numbers

Other structured identifiers

Presidio’s context-aware detection improves accuracy over simple regex-based masking.

De-Identification Strategy

Detected PHI is handled using two approaches:

Placeholder redaction (for example, <PERSON>)

Synthetic replacement using realistic generated data

This ensures privacy while preserving clinical readability for downstream use cases.

Redaction Reporting

For audit and compliance visibility, the system generates a structured redaction summary including counts of detected PHI entities. This provides traceability into what data was removed.

System Architecture

The processing workflow follows a modular pipeline:

User uploads a document via API

FastAPI receives and stores the file temporarily

If the file is a PDF, Poppler converts it into images

Tesseract OCR extracts text

Presidio analyzes the text for PHI entities

Sensitive data is redacted or replaced

The system returns original text, de-identified text, and a redaction report

Technology Stack

Backend Framework: FastAPI
OCR Engine: Tesseract
PDF Conversion: Poppler (pdf2image)
PHI Detection: Microsoft Presidio
Programming Language: Python 3.11
Server: Uvicorn

Project Structure

hipaa-deid-system/

backend/
main.py – FastAPI application entry point
ocr.py – OCR and PDF text extraction
deidentify.py – PHI detection and anonymization logic
report.py – Redaction summary generation
requirements.txt – Dependency list

temp/ – Temporary uploaded files
README.md – Project documentation
.env.example – Environment configuration template

Installation and Setup
Clone the Repository

git clone <repository-url>
cd hipaa-deid-system/backend

Create Virtual Environment

python -m venv venv
venv\Scripts\activate

Install Dependencies

pip install -r requirements.txt

System Dependencies
Tesseract OCR

Install Tesseract OCR and update the executable path in ocr.py:

pytesseract.pytesseract.tesseract_cmd = r"C:\Path\To\tesseract.exe"

Poppler for PDF Processing

Download and extract Poppler. Update the path in ocr.py:

POPPLER_PATH = r"C:\Users\YourName\poppler\poppler-xx.xx.x\Library\bin"

Running the Application

From the backend directory:

uvicorn main:app --reload

Once the server starts, open:

http://127.0.0.1:8000/docs

Use the Swagger interface to upload documents and test the de-identification pipeline.

API Endpoint

POST /deidentify

Input: Multipart file upload

Output includes:

Extracted original text

De-identified text

PHI entity report

Example response:

{
"original_text": "...",
"deidentified_text": "...",
"report": {
"PERSON": 3,
"LOCATION": 1,
"DATE_TIME": 2
}
}

Example

Input:

Patient Name: John Smith
Phone: 9876543210
Visited on: 12/05/2024

Output:

Patient Name: <PERSON>
Phone: <PHONE_NUMBER>
Visited on: <DATE_TIME>

HIPAA Compliance Approach

The system follows the Safe Harbor de-identification method by identifying and removing:

Names

Geographic identifiers

Dates

Contact information

Unique identification numbers

This ensures patient privacy while maintaining document usability.

Design Decisions

Presidio was selected for its healthcare entity recognition capabilities and extensibility.

Tesseract and Poppler were integrated to ensure the system works with scanned clinical documents, not just structured text.

FastAPI was chosen for its performance, asynchronous support, and built-in API documentation.

Limitations

OCR accuracy depends on document quality

Handwritten medical notes are partially supported

The system currently outputs de-identified text rather than downloadable redacted PDFs

Future Enhancements

Confidence scoring for detected entities

Highlighted redactions in UI

Downloadable redacted PDFs

Compliance analytics dashboard

Dockerized deployment

Author

Developed as part of an AI-powered HIPAA Medical De-Identification System assessment.