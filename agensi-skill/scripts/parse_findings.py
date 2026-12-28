"""Parse simple numeric laboratory rows into unverified candidates."""
import re

NUM = r"[+-]?(?:\d+(?:\.\d+)?|\.\d+)"
ROW = re.compile(
    rf"^\s*(?P<name>[A-Za-z][A-Za-z0-9 ()/%+._-]*?)\s{{2,}}"
    rf"(?P<value>{NUM})\s{{2,}}(?P<unit>[^\s]+)\s{{2,}}"
    rf"(?P<low>{NUM})\s*(?:-|–|to)\s*(?P<high>{NUM})\s*$",
    re.IGNORECASE,
)


def parse_findings(text):
    """Return candidates only; caller must verify against the original report."""
    if not isinstance(text, str):
        raise ValueError("text must be a string")
    findings, warnings = [], []
    for line_number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        match = ROW.fullmatch(line)
        if not match:
            warnings.append(f"Line {line_number}: not parsed; review original report.")
            continue
        data = match.groupdict()
        findings.append({
            "name": data["name"].strip(), "value": data["value"],
            "unit": data["unit"], "reference_range": {
                "low": data["low"], "high": data["high"], "unit": data["unit"]},
            "source_line": line_number, "verified": False,
        })
    return {"findings": findings, "warnings": warnings,
            "requires_user_verification": True}
