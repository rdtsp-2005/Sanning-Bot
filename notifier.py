"""
notifier.py
Shows a Windows desktop toast notification with the AI answer.
Uses plyer for cross-version Windows compatibility.
"""

import config
from plyer import notification


def show_answer(answer: str, question: str = ""):
    """
    Display a Windows toast notification.
    Trims the answer if it exceeds MAX_ANSWER_CHARS.
    """
    # Trim very long answers so they fit in the notification
    display = answer
    if len(display) > config.MAX_ANSWER_CHARS:
        display = display[: config.MAX_ANSWER_CHARS - 3] + "..."

    notification.notify(
        title=config.NOTIFICATION_TITLE,
        message=display,
        app_name="Screen Question Bot",
        timeout=config.NOTIFICATION_DURATION,
    )
