"""
region_selector.py
Shows a semi-transparent fullscreen overlay.
User clicks and drags to select a region; returns (x1, y1, x2, y2).
Press Escape to cancel (returns None → full-screen fallback).
"""

import tkinter as tk


def select_region() -> tuple[int, int, int, int] | None:
    """
    Block until the user draws a rectangle on screen.
    Returns (x1, y1, x2, y2) in screen coordinates, or None if cancelled.
    """
    result = {"bbox": None}

    root = tk.Tk()
    root.attributes("-fullscreen", True)
    root.attributes("-alpha", 0.25)          # semi-transparent
    root.attributes("-topmost", True)
    root.configure(cursor="cross", bg="black")
    root.overrideredirect(True)

    canvas = tk.Canvas(root, bg="black", highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # Label hint at the top
    hint = canvas.create_text(
        root.winfo_screenwidth() // 2, 30,
        text="Drag to select scan area   |   ESC to scan full screen",
        fill="white", font=("Segoe UI", 14, "bold"),
    )

    state = {"start_x": 0, "start_y": 0, "rect": None}

    def on_press(event):
        state["start_x"] = event.x
        state["start_y"] = event.y
        if state["rect"]:
            canvas.delete(state["rect"])
        state["rect"] = canvas.create_rectangle(
            event.x, event.y, event.x, event.y,
            outline="#00FF88", width=2, fill="#00FF88", stipple="gray25",
        )

    def on_drag(event):
        canvas.coords(state["rect"],
                      state["start_x"], state["start_y"],
                      event.x, event.y)

    def on_release(event):
        x1 = min(state["start_x"], event.x)
        y1 = min(state["start_y"], event.y)
        x2 = max(state["start_x"], event.x)
        y2 = max(state["start_y"], event.y)
        if x2 - x1 > 10 and y2 - y1 > 10:   # minimum viable selection
            result["bbox"] = (x1, y1, x2, y2)
        root.destroy()

    def on_escape(event):
        root.destroy()   # bbox stays None → full-screen fallback

    canvas.bind("<ButtonPress-1>",   on_press)
    canvas.bind("<B1-Motion>",       on_drag)
    canvas.bind("<ButtonRelease-1>", on_release)
    root.bind("<Escape>",            on_escape)

    root.mainloop()
    return result["bbox"]
