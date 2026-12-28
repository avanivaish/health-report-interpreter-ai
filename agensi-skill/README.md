# Health Report Interpreter — standalone skill

This draft converts the existing backend extraction concept into a local, educational agent skill. It is not a medical device or diagnostic service.

## Layout
- SKILL.md: agent instructions
- scripts/extract_report.py: local PDF/image text extraction
- scripts/validate_report.py: supplied numeric range comparison
- scripts/generate_insights.py: neutral summary formatting
- references/: safety and privacy instructions

## Setup
Python 3.10+ recommended. From this directory:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Image OCR additionally requires the Tesseract executable installed locally. PDF extraction currently reads embedded text only; scanned PDF pages produce warnings rather than automatic OCR. The caller must verify OCR output.

## Data flow
```python
from pathlib import Path
from scripts.extract_report import extract_report
from scripts.validate_report import validate_report
from scripts.generate_insights import generate_insights

# Only use authorized input. Extraction returns raw text; structured findings
# must be supplied by a separate host step and verified by the user.
result = extract_report(Path("synthetic-report.pdf").read_bytes(), "synthetic-report.pdf")
findings = [{"name": "Example", "value": 5, "unit": "units",
             "reference_range": {"low": 3, "high": 7, "unit": "units"}}]
print(generate_insights(findings))
```

There is no automatic text-to-structured-findings parser in this draft. The host agent must obtain and verify structured findings before validation. No external LLM, database or history storage is included.

## Packaging
Agensi-specific format, licensing and publishing requirements are not confirmed. Review those requirements and medical/privacy safeguards before publishing. Use only synthetic data for demonstrations.
