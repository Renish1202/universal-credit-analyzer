import json
from pathlib import Path

RULES = [
    {
        "key": "definitions",
        "rule": "Act must define key terms clearly"
    },
    {
        "key": "obligations",
        "rule": "Act must specify government obligations"
    },
    {
        "key": "responsibilities",
        "rule": "Act must specify responsible authorities"
    },
    {
        "key": "eligibility",
        "rule": "Act must specify eligibility criteria"
    },
    {
        "key": "payments",
        "rule": "Act must specify payment amounts or formulas"
    },
    {
        "key": "penalties",
        "rule": "Act should specify penalties (if applicable)"
    },
    {
        "key": "record_keeping",
        "rule": "Act should specify documentation or record-keeping duties"
    }
]

def check_rules(sections):
    results = []

    for r in RULES:
        key = r["key"]
        text = sections.get(key, "")

        if text and "Not explicitly provided" not in text:
            status = "pass"
            confidence = 90
        else:
            status = "fail"
            confidence = 80

        results.append({
            "rule": r["rule"],
            "status": status,
            "evidence": text,
            "confidence": confidence
        })

    return results

if __name__ == "__main__":
    sec_path = Path("outputs/sections.json")
    if not sec_path.exists():
        raise SystemExit("Run Step D first (outputs/sections.json missing).")

    sections = json.loads(sec_path.read_text(encoding="utf-8"))
    results = check_rules(sections)

    out_path = Path("outputs/rules.json")
    out_path.write_text(json.dumps(results, indent=2), encoding="utf-8")

    print(f"Step-E completed → {out_path}")
