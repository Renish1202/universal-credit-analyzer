# src/extractor.py
import re
import json
from pathlib import Path

print("STARTING EXTRACTOR")


# Utility to get short context around a match
def snippet(text, idx, context=200):
    start = max(0, idx - context)
    end = min(len(text), idx + context)
    return text[start:end].strip().replace("\n", " ")

# Core extractor
def extract_sections(clean_text: str):
    # Lowercase for searching but keep original for snippets
    lower = clean_text.lower()

    sections = {
        "definitions": None,
        "obligations": None,
        "responsibilities": None,
        "eligibility": None,
        "payments": None,
        "penalties": None,
        "record_keeping": None
    }

    # Patterns per field (ordered by priority)
    patterns = {
        "definitions": [
            r'in this section[—\-:\s]+',            # "In this section—" style
            r'“[^”]+”\s+means',                     # quoted term means ...
            r'"\w+" means',                         # "term" means
            r'\bmeaning of\b',
        ],
        "obligations": [
            r'\bmust\b',
            r'\bshall\b',
            r'\brequired to\b',
            r'exercise the power'
        ],
        "responsibilities": [
            r'\bsecretary of state\b',
            r'\bdepartment for communities\b',
            r'\bmust exercise\b',
            r'\bmust increase\b'
        ],
        "eligibility": [
            r'\bclaimant\b',
            r'pre-2026 claimant',
            r'severe conditions criteria claimant',
            r'terminally ill'
        ],
        "payments": [
            r'standard allowance',
            r'lcwra element',
            r'consumer prices index',
            r'uplift percentage',
            r'£\d+[\d\.,]*'
        ],
        "penalties": [
            r'\bpenalt',
            r'\bfine\b',
            r'\benforc',
            r'\bsanction'
        ],
        "record_keeping": [
            r'\brecord\b',
            r'\breport\b',
            r'\breporting\b',
            r'\bretain\b'
        ]
    }

    # For each field, search for first strong match and grab surrounding snippet(s)
    for field, pats in patterns.items():
        found = []
        for pat in pats:
            for m in re.finditer(pat, clean_text, flags=re.IGNORECASE):
                idx = m.start()
                s = snippet(clean_text, idx, context=250)
                # De-duplicate
                if s not in found:
                    found.append(s)
            if found:
                break

        if found:
            # Combine top 3 matches if many
            sections[field] = found[:3]
        else:
            sections[field] = ["Not explicitly provided in this Act"]

    return sections

def save_output(sections: dict, out_json="outputs/sections.json"):
    Path("outputs/evidence").mkdir(parents=True, exist_ok=True)
    # Write JSON-friendly strings (join lists)
    out = {}
    for k,v in sections.items():
        if isinstance(v, list):
            out[k] = " ||| ".join(v) if v and v[0] != "Not explicitly provided in this Act" else v[0]
        else:
            out[k] = v

        # Save separate evidence files for review
        ev_file = Path(f"outputs/evidence/{k}.txt")
        ev_file.write_text("\n\n---\n\n".join(v) if isinstance(v, list) else str(v), encoding="utf-8")

    Path(out_json).write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {out_json} and evidence files in outputs/evidence/")

if __name__ == "__main__":

    input_path = "outputs/clean.txt"
    if not Path(input_path).exists():
        raise SystemExit("Run Step A and B first (outputs/clean.txt missing).")
    raw = Path(input_path).read_text(encoding="utf-8")
    sections = extract_sections(raw)
    print("FINISHED EXTRACTOR")
    save_output(sections)
