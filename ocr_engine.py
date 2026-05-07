"""
ocr_engine.py
Captures the screen (or a selected region) and extracts text using pytesseract.
"""

import pytesseract
from PIL import ImageGrab
import config


def capture_screen(bbox=None):
    """
    Take a screenshot and return a PIL Image.
    bbox: (x1, y1, x2, y2) to capture a specific region, or None for full screen.
    """
    return ImageGrab.grab(bbox=bbox)


def extract_text(image=None, bbox=None):
    """
    Run OCR on the given PIL image (or capture screen if not provided).
    bbox is used when image is None to capture a specific region.
    Returns the raw extracted string.
    """
    pytesseract.pytesseract.tesseract_cmd = config.TESSERACT_CMD

    if image is None:
        image = capture_screen(bbox=bbox)

    text = pytesseract.image_to_string(image, lang="eng")
    return text.strip()
