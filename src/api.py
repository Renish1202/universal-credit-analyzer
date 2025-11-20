from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json
from pathlib import Path

app = FastAPI(
    title="Universal Credit Act Analyzer",
    description="API for analyzing the Universal Credit Act 2025",
    version="1.0.0"
)

# Enable CORS (important for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load final.json when API starts
FINAL_JSON_PATH = Path("outputs/final.json")

@app.get("/")
def home():
    return {"message": "Universal Credit Analyzer API is running!"}

@app.get("/analyze")
def analyze():
    if not FINAL_JSON_PATH.exists():
        return {"error": "final.json not found. Run Step F first."}

    data = json.loads(FINAL_JSON_PATH.read_text(encoding="utf-8"))
    return data

from fastapi import UploadFile, File
import shutil
import subprocess

@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):
    # Step 1 — Save uploaded PDF
    upload_dir = Path("uploads")
    upload_dir.mkdir(exist_ok=True)
    saved_pdf = upload_dir / file.filename

    with open(saved_pdf, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Step 2 — Run your pipeline (A → F)
    try:
        subprocess.run(["python", "src/pdf_to_text.py", str(saved_pdf)], check=True)
        subprocess.run(["python", "src/cleaner.py"], check=True)
        subprocess.run(["python", "src/summarizer.py"], check=True)
        subprocess.run(["python", "src/extractor.py"], check=True)
        subprocess.run(["python", "src/rule_checks.py"], check=True)
        subprocess.run(["python", "src/final_builder.py"], check=True)

    except subprocess.CalledProcessError as e:
        return {"error": f"Pipeline failed at step: {e}"}

    # Step 3 — Return final.json output
    final_path = Path("outputs/final.json")
    if not final_path.exists():
        return {"error": "Final output missing. Pipeline failed."}

    final_data = final_path.read_text(encoding="utf-8")
    return {
        "message": "PDF processed successfully!",
        "result": json.loads(final_data)
    }
