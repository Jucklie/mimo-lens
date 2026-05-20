"""Translation module using MiMo-Reasoning-V2.5."""
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("MIMO_API_KEY", "")
BASE_URL = os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1")
REASONING_MODEL = os.getenv("MIMO_REASONING_MODEL", "MiMo-Reasoning-V2.5")


def translate(
    text: str,
    source_lang: str = "Chinese",
    target_lang: str = "English",
    context: str | None = None,
) -> dict:
    """Translate text using MiMo-Reasoning model.

    Args:
        text: Source text to translate
        source_lang: Source language
        target_lang: Target language
        context: Optional context for better translation

    Returns:
        dict with keys: translation, source, target, model
    """
    system_prompt = (
        f"You are an expert {source_lang}-to-{target_lang} translator. "
        "Translate the text accurately while preserving meaning, tone, and nuance. "
        "For technical terms, keep the original in parentheses if ambiguous. "
        "Return ONLY the translation, no explanations."
    )

    user_msg = f"Translate this {source_lang} text to {target_lang}:\n\n{text}"
    if context:
        user_msg += f"\n\nContext: {context}"

    response = httpx.post(
        f"{BASE_URL}/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={
            "model": REASONING_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_msg},
            ],
            "temperature": 0.2,
            "max_tokens": 4096,
        },
        timeout=60,
    )
    response.raise_for_status()
    translation = response.json()["choices"][0]["message"]["content"]

    return {
        "translation": translation,
        "source_text": text,
        "source_lang": source_lang,
        "target_lang": target_lang,
        "model": REASONING_MODEL,
    }


def translate_batch(texts: list[str], source_lang: str = "Chinese", target_lang: str = "English") -> list[dict]:
    """Translate multiple text segments."""
    return [translate(t, source_lang, target_lang) for t in texts if t.strip()]
