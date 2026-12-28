"""Validate user-provided structured laboratory findings without clinical inference."""
from decimal import Decimal, InvalidOperation


def _number(value):
    if isinstance(value, bool) or value is None:
        return None
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError):
        return None
    return result if result.is_finite() else None


def validate_report(findings):
    """Compare numeric findings only with explicit bounds in matching units."""
    if not isinstance(findings, list):
        raise ValueError("findings must be a list")
    results = []
    for item in findings:
        if not isinstance(item, dict):
            results.append({"status": "unassessable", "reason": "Invalid finding"})
            continue
        name = item.get("name")
        value = _number(item.get("value"))
        unit = item.get("unit")
        ref = item.get("reference_range")
        base = {"name": name, "value": item.get("value"), "unit": unit}
        if item.get("verified") is False:
            results.append({**base, "status": "unassessable", "reason": "Candidate requires user verification"})
            continue
        if not isinstance(name, str) or not name.strip() or value is None or not isinstance(unit, str) or not unit.strip():
            results.append({**base, "status": "unassessable", "reason": "Missing name, numeric value, or unit"})
            continue
        if not isinstance(ref, dict) or ref.get("unit") != unit:
            results.append({**base, "status": "unassessable", "reason": "Missing range or unit mismatch"})
            continue
        low, high = _number(ref.get("low")), _number(ref.get("high"))
        if (low is None and high is None) or (ref.get("low") is not None and low is None) or (ref.get("high") is not None and high is None) or (low is not None and high is not None and low > high):
            results.append({**base, "status": "unassessable", "reason": "Invalid or missing reference bounds"})
            continue
        status = "below_range" if low is not None and value < low else "above_range" if high is not None and value > high else "within_supplied_range"
        results.append({**base, "status": status, "reference_range": ref})
    return results
