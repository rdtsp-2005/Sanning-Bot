"""
main.py
Entry point for Screen Question Bot.
Registers the global hotkey and orchestrates:
  screen capture → OCR → question detection → AI answer → notification
"""

# Suppress gRPC "ALTS creds ignored" warning (harmless, appears when not on GCP)
import os
os.environ["GRPC_VERBOSITY"] = "ERROR"

import threading
import keyboard
import config
import ocr_engine
import question_detector
import ai_client
import notifier
import region_selector


def on_hotkey():
    """Called every time the hotkey is pressed. Runs on a background thread."""
    print("\n[Bot] Hotkey detected – opening region selector...")

    try:
        # 1. Let user select area (ESC = full screen)
        bbox = region_selector.select_region()
        if bbox:
            print(f"[Bot] Selected region: {bbox}")
        else:
            print("[Bot] No region selected – scanning full screen.")

        # 2. OCR the selected area (or full screen)
        text = ocr_engine.extract_text(bbox=bbox)
        print(f"[OCR] Extracted {len(text)} characters.")

        if not text:
            notifier.show_answer("⚠ No text found in selected area.")
            return

        # 3. Find the question
        question = question_detector.find_question(text)
        if not question:
            notifier.show_answer("⚠ No question detected in selected area.")
            print("[Bot] No question found.")
            return

        print(f"[Question] {question}")

        # 4. Ask the AI
        print(f"[AI] Sending to {config.ACTIVE_AI}…")
        answer = ai_client.get_answer(question)
        print(f"[Answer] {answer}")

        # 5. Show notification (answer only)
        notifier.show_answer(answer, question)

    except Exception as exc:
        error_msg = f"Error: {exc}"
        print(f"[Error] {error_msg}")
        notifier.show_answer(f"⚠ {error_msg}")


def main():
    print("=" * 55)
    print("  Screen Question Bot")
    print(f"  Active AI : {config.ACTIVE_AI.upper()}")
    print(f"  Hotkey    : {config.HOTKEY}")
    print("  Press hotkey → drag to select area → answer pops up.")
    print("  Press ESC on overlay to scan the full screen instead.")
    print("  Press Ctrl+C here to exit.")
    print("=" * 55)

    # Run the handler on a daemon thread so the hotkey doesn't block
    keyboard.add_hotkey(
        config.HOTKEY,
        lambda: threading.Thread(target=on_hotkey, daemon=True).start(),
    )

    try:
        keyboard.wait()          # blocks forever until Ctrl+C
    except KeyboardInterrupt:
        print("\n[Bot] Stopped.")


if __name__ == "__main__":
    main()
