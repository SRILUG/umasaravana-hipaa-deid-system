import pytesseract
from pdf2image import convert_from_path

pytesseract.pytesseract.tesseract_cmd = r"C:\Users\WinUser\hipaa-deid-system\tesseract.exe"

POPPLER_PATH = r"C:\Users\WinUser\poppler\poppler-25.12.0\Library\bin"


def extract_text(file_path):

    pages = convert_from_path(
        file_path,
        poppler_path=POPPLER_PATH
    )

    text = ""

    for page in pages:
        text += pytesseract.image_to_string(page)

    return text