"""OCR module using MiMo-VL-V2.5 multimodal model."""
import os
import base64
import httpx
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("MIMO_API_KEY", "")
BASE_URL = os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1")
VL_MODEL = os.getenv("MIMO_VL_MODEL", "MiMo-VL-V2.5")


def encode_image(image_path: str) -> str:
    """Encode image to base64 for API consumption."""
    path = Path(image_path)
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")

    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def extract_text(image_path: str, source_lang: str = "Chinese") -> dict:
    """Extract text from image using MiMo-VL multimodal model.

    Returns:
        dict with keys: text (extracted), confidence, regions
    """
    img_b64 = encode_image(image_path)
    ext = Path(image_path).suffix.lstrip(".").lower()
    mime_map = {"jpg": "jpeg", "jpeg": "jpeg", "png": "png", "webp": "webp", "gif": "gif"}
    mime = f"image/{mime_map.get(ext, 'png')}"

    response = httpx.post(
        f"{BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={
            "model": VL_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        f"You are an OCR specialist. Extract ALL {source_lang} text from the image. "
                        "Return the text exactly as it appears, preserving line breaks and structure. "
                        "If there are multiple text regions, separate them with ---. "
                        "Only return the extracted text, nothing else."
                    ),
                },
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": f"Extract all {source_lang} text from this image:"},
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:{mime};base64,{img_b64}"},
                        },
                    ],
                },
            ],
            "temperature": 0.1,
            "max_tokens": 4096,
        },
        timeout=60,
    )
    response.raise_for_status()
    extracted = response.json()["choices"][0]["message"]["content"]

    return {"text": extracted, "source_lang": source_lang, "model": VL_MODEL}
