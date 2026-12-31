"""Check structural links only. No project edits or network access."""
import json
import re
import sys
from pathlib import Path


def validate(data):
    errors = []
    phase = data.get("phase")
    rows = data.get("records")
    if type(phase) is not int or phase not in (1, 2) or not isinstance(rows, list):
        return ["Expected phase 1 or 2 and a records array"]
    index = {}
    for row in rows:
        key = row.get("id") if isinstance(row, dict) else None
        if not isinstance(key, str) or not re.fullmatch(r"[A-Z]+-[A-Za-z0-9-]+", key):
            errors.append("Invalid record ID")
            continue
        if key in index:
            errors.append("Duplicate " + key)
        index[key] = row

    def ids(kind):
        return {k for k in index if k.split("-")[0] == kind}

    for kind in (["UN"] if phase == 1 else ["UN", "SR", "SW", "AC"]):
        if not ids(kind):
            errors.append("Missing " + kind)
    covered, criteria = set(), set()
    for key, row in index.items():
        kind = key.split("-")[0]

        def required(field):
            value = row.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{key}: missing {field}")

        def refs(field, allowed):
            values = row.get(field)
            if not isinstance(values, list) or not values:
                errors.append(f"{key}: expected nonempty {field}")
                return set()
            valid = set()
            for item in values:
                if not isinstance(item, str) or item not in index or item.split("-")[0] not in allowed.split():
                    errors.append(f"{key}: invalid {field} reference {item}")
                else:
                    valid.add(item)
            return valid

        required("text")
        if kind == "UN":
            refs("sources", "VOC EV PR")
            if row.get("scope") == "deferred":
                required("reason")
            elif row.get("scope") != "included":
                errors.append(key + ": invalid scope")
        elif kind == "SR":
            covered.update(refs("sources", "UN RCM ADR IF CON"))
            refs("units", "SW")
        elif kind == "AC":
            required("rationale")
            parent = row.get("sr")
            if not isinstance(parent, str) or parent not in ids("SR"):
                errors.append(key + ": invalid sr")
            else:
                criteria.add(parent)
        elif kind == "CQA":
            if row.get("class") not in ("Critical", "Major", "Minor"):
                errors.append(key + ": invalid CQA class")
            required("rationale")
            refs("requirements", "SR")
            refs("risks", "R")
        elif kind == "RCM":
            refs("risks", "R")
            required("rationale")
            required("target")
        elif kind == "EXT":
            refs("used_by", "SW")
        elif kind == "DF":
            refs("interfaces", "IF")
    if phase == 2:
        for key in sorted(ids("UN")):
            if index[key].get("scope") == "included" and key not in covered:
                errors.append(key + ": missing SR")
        for key in sorted(ids("SR") - criteria):
            errors.append(key + ": missing AC")
    return errors


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: validate-traceability.py trace.json")
    try:
        document = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        issues = validate(document) if isinstance(document, dict) else ["Expected an object"]
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
    if issues:
        sys.exit("\n".join(issues))
    print("Structural checks passed. Human review and PO approval remain separate.")
