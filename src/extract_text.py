from pdfminer.high_level import extract_text
from pathlib import Path

def extract_pdf_text(pdf_path):
    return extract_text(pdf_path)

if __name__ == "__main__":
    text = extract_pdf_text("data/ukpga_20250022_en.pdf")
    Path("outputs").mkdir(exist_ok=True)
    open("outputs/raw.txt", "w", encoding="utf-8").write(text)
    print("Extracted → outputs/raw.txt")

