---
name: health-report-interpreter
description: Explain user-provided laboratory report findings in plain language using supplied values, units and reference ranges. Educational only; not diagnosis or treatment.
---

# Health report interpreter

## Workflow
1. Obtain consent before processing sensitive data.
2. Extract text locally where supported. Confirm uncertain OCR and missing values with the user.
3. Identify test names, values, units and supplied laboratory reference ranges.
4. Compare only matching units and explicit ranges; never invent values or ranges.
5. Explain findings neutrally and advise discussion with a qualified clinician.
6. Never diagnose, prescribe, change medication, or assign an arbitrary risk score.
7. If emergency symptoms are reported, direct the user to local emergency services.

## Privacy
Do not transmit identifiable report data to external services without explicit authorization and host support. Do not retain or log report content. Minimize identifiers in output.

## Output
- Reported findings
- Reference range comparison where available
- Uncertain or missing information
- Questions for a clinician
- Educational disclaimer

Follow references/medical_safety.md and references/privacy_guidelines.md when available.

## Candidate parsing
The local parser recognizes only simple numeric rows separated by multiple spaces. Candidates are unverified. Ask the user to confirm names, values, units and ranges against the original report before setting verified to true. Do not silently confirm candidates. Unsupported lines require manual review; never claim a report was fully parsed.
