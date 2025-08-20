import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import tkinter as tk
from tkinter import messagebox
import threading
import time
import platform
from time import sleep

# Platform-specific sound handling
if platform.system() == "Windows":
    try:
        import winsound
        SOUND_AVAILABLE = True
    except ImportError:
        SOUND_AVAILABLE = False
else:
    SOUND_AVAILABLE = False

# --- Setup ---
root = ttk.Window(themename="superhero")
root.title("PDA Palindrome Checker")
root.geometry("900x800")
root.resizable(False, False)

dark_mode = False
mode = tk.StringVar(value="standard")

# --- Functions ---

def is_valid_input(s):
    """Validate input string based on current mode (standard a/b or numeric 0-9)."""
    if mode.get() == "numeric":
        return all(c in '0123456789' for c in s)
    return all(c in 'ab' for c in s)

def show_length_stats(s):
    """Return descriptive statistics about the input string length."""
    length = len(s)
    if length > 10:
        return "Long string (10+ chars)"
    elif length > 5:
        return "Medium string (6-10 chars)"
    else:
        return "Short string (≤5 chars)"

def play_sound(is_palindrome):
    """Play a sound based on palindrome result if sound is available."""
    if not SOUND_AVAILABLE:
        return
    
    try:
        if is_palindrome:
            winsound.Beep(1000, 300)  # High pitch for success
        else:
            winsound.Beep(400, 300)   # Low pitch for failure
    except Exception:
        pass  # Gracefully handle any sound errors

def add_to_history(input_str, is_palindrome):
    """Add input and result to the history listbox."""
    status = "✓" if is_palindrome else "✗"
    history_listbox.insert(0, f"{status} {input_str}")

def export_results():
    """Export palindrome checking history to a text file."""
    try:
        with open("palindrome_results.txt", "w", encoding="utf-8") as f:
            for i in range(history_listbox.size()):
                f.write(history_listbox.get(i) + "\n")
        status_bar.config(text="All history exported to palindrome_results.txt")
    except Exception as e:
        status_bar.config(text=f"Export failed: {str(e)}")
        messagebox.showerror("Export Error", f"Failed to export results: {str(e)}")



def show_help():
    """Display help information about the palindrome checker."""
    help_text = """Palindrome Checker Help:
    
1. Enter a string containing 'a' and 'b' (Standard mode) or numbers 0-9 (Numeric mode).
2. Palindrome checking is automatic while typing.
3. View detailed stack operations animation below.
4. Use Export button to save results to a text file.
5. Toggle between Dark Mode (Superhero theme) and Light Mode (Flatly theme).
6. View history of all checked strings with their results.

Note: Sound effects are only available on Windows systems.
"""
    messagebox.showinfo("Help", help_text)

def toggle_dark_mode():
    """Toggle between dark and light themes."""
    global dark_mode
    dark_mode = not dark_mode
    theme = "superhero" if dark_mode else "flatly"
    root.style.theme_use(theme)

def animate_stack_operations(input_str):
    """Animate the stack operations for palindrome checking with visual feedback."""
    stack_output.delete(1.0, tk.END)
    stack_output.insert(tk.END, "Starting animation...\n\n")
    root.update()
    
    stack = []
    n = len(input_str)
    
    # Push animation
    for i in range(n // 2):
        stack.append(input_str[i])
        stack_output.insert(tk.END, f"→ Pushed '{input_str[i]}'\n")
        root.update()
        sleep(0.3)
    
    # Compare animation
    start = n // 2 if n % 2 == 0 else (n // 2 + 1)
    palindrome = True
    for i in range(start, n):
        if stack and stack[-1] == input_str[i]:
            popped = stack.pop()
            stack_output.insert(tk.END, f"← Popped '{popped}' (Matches '{input_str[i]}')\n")
        else:
            palindrome = False
            stack_output.insert(tk.END, f"✗ Mismatch at position {i}\n")
        root.update()
        sleep(0.3)

    # Length stats
    stack_output.insert(tk.END, f"\nLength Analysis: {show_length_stats(input_str)}\n")

    result_label.config(text="Palindrome ✓" if palindrome else "Not a Palindrome ✗")
    add_to_history(input_str, palindrome)
    play_sound(palindrome)

def simulate():
    """Simulate palindrome checking with input validation and timing."""
    input_str = entry.get().strip()
    cleaned_input = input_str.replace(" ", "").lower()

    if not cleaned_input:
        result_label.config(text="Enter input.")
        return
    
    if not is_valid_input(cleaned_input):
        result_label.config(text="Invalid input for current mode!")
        return

    start_time = time.perf_counter()
    threading.Thread(target=animate_stack_operations, args=(cleaned_input,), daemon=True).start()
    end_time = time.perf_counter()
    status_bar.config(text=f"Processed in {(end_time-start_time)*1000:.2f} ms")

def on_key_release(event):
    """Handle key release events for real-time palindrome checking."""
    input_str = entry.get().strip()
    if input_str:
        simulate()
    else:
        result_label.config(text="")
        stack_output.delete(1.0, tk.END)

# --- Widgets ---

# Title
ttk.Label(root, text="PDA Palindrome Checker", font=("Helvetica", 22)).pack(pady=10)

# Entry
entry = ttk.Entry(root, font=("Helvetica", 18), width=30)
entry.pack(pady=10)
entry.bind("<KeyRelease>", on_key_release)

# Mode selection
ttk.Label(root, text="Mode:").pack(pady=2)
ttk.Radiobutton(root, text="Standard (a/b)", variable=mode, value="standard").pack()
ttk.Radiobutton(root, text="Numeric (0-9)", variable=mode, value="numeric").pack()

# Result label
result_label = ttk.Label(root, text="", font=("Helvetica", 16))
result_label.pack(pady=10)

# Stack output
stack_output = tk.Text(root, height=12, width=50, font=("Courier", 12))
stack_output.pack(pady=10)

# History Listbox
ttk.Label(root, text="History:").pack(pady=5)
history_listbox = tk.Listbox(root, height=5, width=50)
history_listbox.pack(pady=5)

# Buttons Frame
button_frame = ttk.Frame(root)
button_frame.pack(pady=10)

ttk.Button(button_frame, text="Export Results", command=export_results).pack(side=LEFT, padx=5)
ttk.Button(button_frame, text="Toggle Dark Mode", command=toggle_dark_mode).pack(side=LEFT, padx=5)
ttk.Button(button_frame, text="Help", command=show_help).pack(side=LEFT, padx=5)

# Status Bar
status_bar = ttk.Label(root, text="Ready", font=("Helvetica", 10), anchor="w")
status_bar.pack(side=BOTTOM, fill=X)

# --- Mainloop ---
root.mainloop()
