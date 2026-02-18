import math

import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Graphical Calculator")
root.geometry("350x500")
root.resizable(False, False)

# Entry field (display)
display = tk.Entry(root, font=("Arial", 24), borderwidth=5, relief="ridge", justify="right")
display.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# Functions
def click_button(value):
    display.insert(tk.END, value)

def clear_display():
    display.delete(0, tk.END)

def calculate():
    try:
        expression = display.get()
        result = eval(expression)
        display.delete(0, tk.END)
        display.insert(tk.END, str(result))
    except:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")

# Button layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "C", "+"],
    ["(", ")", "^", "="]
]

# Create buttons
for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    for button in row:
        if button == "=":
            btn = tk.Button(frame, text=button, font=("Arial", 18),
                            command=calculate)
        elif button == "C":
            btn = tk.Button(frame, text=button, font=("Arial", 18),
                            command=clear_display)
        elif button == "^":
            btn = tk.Button(frame, text=button, font=("Arial", 18),
                            command=lambda: click_button("**"))
        else:
            btn = tk.Button(frame, text=button, font=("Arial", 18),
                            command=lambda b=button: click_button(b))
        btn.pack(side="left", expand=True, fill="both")

# Run application
root.mainloop()
