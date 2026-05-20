# MiMo Lens — Chinese OCR & Auto-Translation

Extract Chinese text from images and translate to English instantly. Powered by Xiaomi MiMo multimodal AI.

![MiMo Lens](https://img.shields.io/badge/MiMo-VL%20%2B%20Reasoning-ff6b35) ![Python](https://img.shields.io/badge/python-3.11%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green)

## How it works

```
Image (screenshot, photo, document)
    ↓
MiMo-VL-V2.5 (OCR — extract Chinese text)
    ↓
MiMo-Reasoning-V2.5 (translate to English)
    ↓
Output (terminal, clipboard, or web UI)
```

## Features

- **OCR** — Extract Chinese text from screenshots, photos, documents, UI mockups
- **Translation** — Accurate Chinese → English with context awareness
- **CLI** — Single command: `mimo-lens scan image.png`
- **Web UI** — Drag & drop interface for quick translations
- **Clipboard** — Auto-copy results with `--copy` flag
- **Batch** — Process multiple images in sequence

## Installation

```bash
git clone https://github.com/Jucklie/mimo-lens.git
cd mimo-lens
pip install -e .
```

## Usage

### CLI

```bash
# Full pipeline: OCR + translate
mimo-lens scan screenshot.png

# OCR only (no translation)
mimo-lens ocr document.png

# Translate text directly
mimo-lens trans "你好世界"

# With options
mimo-lens scan ui-mockup.png --target Japanese --copy --context "mobile app UI"
```

### Web UI

```bash
cd web
uvicorn app:app --reload --port 8000
```

Open `http://localhost:8000` — drag & drop images for instant translation.

### Python API

```python
from src.pipeline import process_image

result = process_image("screenshot.png")
print(result["translated_text"])
```

## Configuration

```bash
export MIMO_API_KEY="your-api-key"
```

Or create `.env`:

```
MIMO_API_KEY=your-api-key
MIMO_BASE_URL=https://api.xiaomimimo.com/v1
MIMO_VL_MODEL=MiMo-VL-V2.5
MIMO_REASONING_MODEL=MiMo-Reasoning-V2.5
```

## Project Structure

```
mimo-lens/
├── src/
│   ├── ocr.py          # MiMo-VL OCR extraction
│   ├── translator.py   # MiMo-Reasoning translation
│   ├── pipeline.py     # Combined OCR → translate
│   └── cli.py          # CLI interface
├── web/
│   ├── app.py          # FastAPI web server
│   └── templates/      # Web UI
├── tests/
├── pyproject.toml
└── README.md
```

## Models Used

| Task | Model | Why |
|------|-------|-----|
| OCR | MiMo-VL-V2.5 | Multimodal — reads text from images natively |
| Translation | MiMo-Reasoning-V2.5 | Strong reasoning for nuanced translation |

## Use Cases

- Translate Chinese app screenshots for localization review
- Read Chinese documentation/papers without copy-pasting
- Translate WeChat/Weibo screenshots
- Process Chinese invoices, receipts, signage
- Localization QA — compare UI text against translations

## License

MIT
