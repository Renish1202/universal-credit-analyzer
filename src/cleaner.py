import re

def clean_text(text):
    text = re.sub(r"Universal Credit Act 2025.*\n", "", text)
    text = re.sub(r"\n{2,}", "\n\n", text)
    return text.strip()

if __name__ == "__main__":
    raw = open("outputs/raw.txt", "r", encoding="utf-8").read()
    cleaned = clean_text(raw)
    open("outputs/clean.txt", "w", encoding="utf-8").write(cleaned)
    print("Cleaned → outputs/clean.txt")
