"""Local report text extraction; no network or persistent temporary files."""
from io import BytesIO
from pathlib import Path


def extract_report(data: bytes, filename: str) -> dict:
    """Return extracted text and warnings. Caller supplies authorized bytes."""
    suffix = Path(filename).suffix.lower()
    if not data:
        raise ValueError("Empty input")
    if len(data) > 20 * 1024 * 1024:
        raise ValueError("Input exceeds 20 MiB")
    warnings = []
    if suffix == ".pdf":
        import pdfplumber
        pages = []
        with pdfplumber.open(BytesIO(data)) as pdf:
            if len(pdf.pages) > 50:
                raise ValueError("PDF exceeds 50 pages")
            for index, page in enumerate(pdf.pages, 1):
                text = page.extract_text() or ""
                if not text.strip():
                    warnings.append(f"Page {index}: no embedded text; scanned pages require separate OCR.")
                pages.append(text)
        return {"text": "\n".join(pages), "warnings": warnings}
    if suffix in {".png", ".jpg", ".jpeg"}:
        from PIL import Image, ImageOps
        import pytesseract
        with Image.open(BytesIO(data)) as image:
            image = ImageOps.exif_transpose(image)
            text = pytesseract.image_to_string(image)
        warnings.append("OCR output may contain errors; verify values and units.")
        return {"text": text, "warnings": warnings}
    raise ValueError("Unsupported format; use PDF, PNG, or JPEG")
