import tkinter as tk
from tkinter import font

# Initialize a hidden root window (required before querying fonts)
root = tk.Tk()
root.withdraw()

# Get a sorted, duplicate-free list of font family names
available_fonts = sorted(set(font.families()))

for f in available_fonts:
    print(f)

root.destroy()