"""
ai_client.py
Sends a question to Google Gemini and returns the answer string.
"""

import time
import config

# ── System prompt ─────────────────────────────────────────────────────────────
SYSTEM_PROMPT = (
    "You are a helpful assistant. Answer the question concisely in 1-3 sentences. "
    "Give ONLY the answer, no preamble, no explanation of what the question is."
)


def get_answer(question: str) -> str:
    """Send question to Gemini and return the answer."""
    from google import genai
    from google.genai import types

    client = genai.Client(api_key=config.GEMINI_API_KEY)

    # Retry up to 3 times with backoff for rate-limit errors
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=config.GEMINI_MODEL,
                contents=question,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    max_output_tokens=200,
                    temperature=0.2,
                ),
            )
            return response.text.strip()
        except Exception as e:
            err = str(e)
            is_rate_limit = "429" in err or "ResourceExhausted" in err or "quota" in err.lower()
            if is_rate_limit and attempt < 2:
                wait = 15 * (attempt + 1)   # 15s, then 30s
                print(f"[Gemini] Rate limit hit – retrying in {wait}s…")
                time.sleep(wait)
            else:
                raise
