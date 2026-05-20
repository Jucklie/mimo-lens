"""Tests for MiMo Lens pipeline."""
from unittest.mock import patch, MagicMock
from src.ocr import extract_text
from src.translator import translate


@patch("src.ocr.httpx.post")
def test_extract_text(mock_post, tmp_path):
    # Create a dummy image
    img = tmp_path / "test.png"
    img.write_bytes(b"\x89PNG\r\n\x1a\n" + b"\x00" * 100)

    mock_resp = MagicMock()
    mock_resp.json.return_value = {
        "choices": [{"message": {"content": "你好世界"}}]
    }
    mock_resp.raise_for_status = MagicMock()
    mock_post.return_value = mock_resp

    result = extract_text(str(img), "Chinese")
    assert result["text"] == "你好世界"
    assert result["source_lang"] == "Chinese"


@patch("src.translator.httpx.post")
def test_translate(mock_post):
    mock_resp = MagicMock()
    mock_resp.json.return_value = {
        "choices": [{"message": {"content": "Hello World"}}]
    }
    mock_resp.raise_for_status = MagicMock()
    mock_post.return_value = mock_resp

    result = translate("你好世界", "Chinese", "English")
    assert result["translation"] == "Hello World"
    assert result["source_lang"] == "Chinese"
    assert result["target_lang"] == "English"
