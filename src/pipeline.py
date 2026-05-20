"""End-to-end pipeline: Image → OCR → Translation."""
from .ocr import extract_text
from .translator import translate


def process_image(
    image_path: str,
    source_lang: str = "Chinese",
    target_lang: str = "English",
    context: str | None = None,
) -> dict:
    """Full pipeline: extract text from image and translate.

    Args:
        image_path: Path to image file
        source_lang: Language in the image
        target_lang: Target translation language
        context: Optional context hint

    Returns:
        dict with ocr_result, translation_result, and combined output
    """
    # Step 1: OCR
    ocr_result = extract_text(image_path, source_lang)

    # Step 2: Translate
    translation_result = translate(
        ocr_result["text"],
        source_lang,
        target_lang,
        context,
    )

    return {
        "original_text": ocr_result["text"],
        "translated_text": translation_result["translation"],
        "source_lang": source_lang,
        "target_lang": target_lang,
        "ocr_model": ocr_result["model"],
        "translation_model": translation_result["model"],
    }
