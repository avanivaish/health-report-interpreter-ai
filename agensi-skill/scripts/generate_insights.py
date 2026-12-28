"""Format validated findings; does not diagnose or assess clinical risk."""
from validate_report import validate_report


def generate_insights(findings):
    validated = validate_report(findings)
    lines = []
    for item in validated:
        name = item.get("name") or "Unidentified finding"
        status = item["status"]
        if status == "unassessable":
            lines.append(f"{name}: Cannot compare with a reference range ({item['reason']}).")
        else:
            label = {"below_range": "below", "above_range": "above", "within_supplied_range": "within"}[status]
            lines.append(f"{name}: Reported value {item['value']} {item['unit']} is {label} the supplied reference range.")
    return {"findings": lines, "disclaimer": "Educational information only. A reference-range comparison does not establish health status or a diagnosis. Discuss results with a qualified clinician."}
