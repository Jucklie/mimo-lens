"""Web interface for MiMo Lens."""
import os
import tempfile
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from fastapi.responses import JSONResponse

import sys
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.pipeline import process_image
from src.ocr import extract_text
from src.translator import translate

app = FastAPI(title="MiMo Lens", version="0.2.1")
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")


@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/api/scan")
async def api_scan(
    image: UploadFile = File(...),
    source_lang: str = Form("Chinese"),
    target_lang: str = Form("English"),
    context: str = Form(""),
):
    """Process image: OCR + translate."""
    suffix = Path(image.filename).suffix
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        content = await image.read()
        tmp.write(content)
        tmp_path = tmp.name

    try:
        result = process_image(
            tmp_path,
            source_lang,
            target_lang,
            context if context else None,
        )
        return JSONResponse(result)
    finally:
        os.unlink(tmp_path)


@app.post("/api/translate")
async def api_translate(
    text: str = Form(...),
    source_lang: str = Form("Chinese"),
    target_lang: str = Form("English"),
):
    """Translate text directly."""
    result = translate(text, source_lang, target_lang)
    return JSONResponse(result)
