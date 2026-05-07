# ============================================================
#  Screen Question Bot – Configuration
# ============================================================

# ── API Key ──────────────────────────────────────────────────
GEMINI_API_KEY = "AIzaSyC6hEB1ISWp4oPWpW_BwLkJSGNV5DHTQUU"

# ── Hotkey to trigger the scan ───────────────────────────────
HOTKEY = "ctrl+shift+q"

# ── Notification settings ────────────────────────────────────
NOTIFICATION_TITLE    = "Answer"
NOTIFICATION_DURATION = 10          # seconds the toast stays visible
MAX_ANSWER_CHARS      = 250         # trim long answers for the notification

# ── OCR / Tesseract ──────────────────────────────────────────
# If Tesseract is not on your PATH, set the full path here.
TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# ── Active AI provider ───────────────────────────────────────
ACTIVE_AI = "gemini"

# ── Gemini model ─────────────────────────────────────────────
GEMINI_MODEL = "gemini-2.0-flash"
