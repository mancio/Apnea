import tkinter as tk
from tkinter import ttk
import sys
import os

# === SETTINGS YOU CAN CHANGE ===
INTERVAL_MINUTES = 20   # how often to show the banner
DISPLAY_SECONDS = 10    # how long the banner stays visible
WINDOW_WIDTH = 320
WINDOW_HEIGHT = 140
LOGO_FILENAME = "logo.png"   # your logo file (PNG, GIF, etc.)
# ===============================


def resource_path(relative_path: str) -> str:
    """
    Get absolute path to resource, works for dev and for PyInstaller bundle.
    """
    try:
        # When using PyInstaller
        base_path = sys._MEIPASS
    except Exception:
        # When running from source
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


def center_window(win: tk.Toplevel, width: int, height: int):
    win.update_idletasks()
    screen_width = win.winfo_screenwidth()
    screen_height = win.winfo_screenheight()

    x = (screen_width // 2) - (width // 2)
    y = int(screen_height * 0.15)  # near top of the screen
    win.geometry(f"{width}x{height}+{x}+{y}")


def show_banner():
    # Create the popup window
    banner = tk.Toplevel(root)
    banner.overrideredirect(True)  # no title bar
    banner.attributes("-topmost", True)  # always on top

    center_window(banner, WINDOW_WIDTH, WINDOW_HEIGHT)

    # Container frame
    frame = ttk.Frame(banner, padding=10)
    frame.pack(fill="both", expand=True)

    # Try to load the logo
    logo_path = resource_path(LOGO_FILENAME)
    logo_img = None
    if os.path.exists(logo_path):
        try:
            logo_img = tk.PhotoImage(file=logo_path)
        except Exception:
            logo_img = None

    # Layout: logo (if any) + text
    if logo_img:
        logo_label = ttk.Label(frame, image=logo_img)
        logo_label.image = logo_img  # keep reference
        logo_label.pack(pady=(0, 8))

    title_label = ttk.Label(frame, text="Remember to breathe", font=("Segoe UI", 14, "bold"))
    title_label.pack()

    message_label = ttk.Label(
        frame,
        text="Take 3 slow, deep breaths.\nInhale… exhale…",
        font=("Segoe UI", 11),
        justify="center"
    )
    message_label.pack(pady=(5, 5))

    # Close button (optional)
    close_btn = ttk.Button(frame, text="OK", command=banner.destroy)
    close_btn.pack(pady=(5, 0))

    # Auto-close after DISPLAY_SECONDS
    banner.after(DISPLAY_SECONDS * 1000, banner.destroy)

    # Schedule the next reminder
    root.after(INTERVAL_MINUTES * 60 * 1000, show_banner)


if __name__ == "__main__":
    # Hidden root window
    root = tk.Tk()
    root.withdraw()  # hide main window, only show popups

    # Start first banner after a short delay (e.g. 10 seconds)
    root.after(10 * 1000, show_banner)

    # Tkinter main loop (keeps app running in background)
    root.mainloop()
