import json
from pathlib import Path
from datetime import datetime

def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def load_text(path):
    return Path(path).read_text(encoding="utf-8")

if __name__ == "__main__":
    # Required input files
    summary_path = "outputs/summary.txt"
    sections_path = "outputs/sections.json"
    rules_path = "outputs/rules.json"

    # Check existence
    if not Path(summary_path).exists():
        raise SystemExit("ERROR: Run Step C first → outputs/summary.txt missing.")

    if not Path(sections_path).exists():
        raise SystemExit("ERROR: Run Step D first → outputs/sections.json missing.")

    if not Path(rules_path).exists():
        raise SystemExit("ERROR: Run Step E first → outputs/rules.json missing.")

    # Load content
    summary = load_text(summary_path)
    sections = load_json(sections_path)
    rules = load_json(rules_path)

    # Create final combined JSON
    final = {
        "metadata": {
            "act_title": "Universal Credit Act 2025",
            "created_at": datetime.utcnow().isoformat() + "Z",
            "source_pdf": "ukpga_20250022_en.pdf"
        },
        "summary": summary,
        "extracted_sections": sections,
        "rule_checks": rules
    }

    # Save final JSON
    out_path = "outputs/final.json"
    Path(out_path).write_text(json.dumps(final, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Step-F completed → {out_path}")
