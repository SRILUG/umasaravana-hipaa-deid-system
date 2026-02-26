from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil
import uuid
import os

from ocr import extract_text
from deidentify import deidentify_text
from report import generate_report

app = FastAPI()

# ✅ ADD CORS HERE
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMP_DIR = os.path.join(BASE_DIR, "temp")

os.makedirs(TEMP_DIR, exist_ok=True)


@app.post("/deidentify")
async def deidentify(file: UploadFile = File(...)):

    file_id = str(uuid.uuid4())
    file_path = os.path.join(TEMP_DIR, f"{file_id}_{file.filename}")

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text using OCR
    text = extract_text(file_path)

    # De-identify
    cleaned_text, results = deidentify_text(text)

    # Generate report
    report = generate_report(results)

    return {
        "original_text": text,
        "deidentified_text": cleaned_text,
        "report": report
    }