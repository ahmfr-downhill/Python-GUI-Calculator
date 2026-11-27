
import tkinter as tk

# Main window
window = tk.Tk()
window.title("Aref Calculator")
window.geometry("340x480")
window.resizable(False, False)
window.configure(bg="#202124")

# Display
display = tk.Entry(
    window,
    font=("Arial", 26),
    bg="#303134",
    fg="white",
    insertbackground="white",
    justify="right",
    bd=0
)
display.pack(fill="x", padx=15, pady=20, ipady=15)


# Button click function
def click(value):
    display.insert(tk.END, str(value))


# Clear function
def clear():
    display.delete(0, tk.END)


# Calculate function
def calculate():
    expression = display.get()

    try:
        result = eval(expression)
        display.delete(0, tk.END)
        display.insert(0, str(result))

    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Error")


# Button frame
button_frame = tk.Frame(window, bg="#202124")
button_frame.pack(expand=True, fill="both", padx=10, pady=10)

# Button layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

# Create buttons
for row_index, row in enumerate(buttons):

    for col_index, value in enumerate(row):

        if value == "=":
            command = calculate
        else:
            command = lambda v=value: click(v)

        color = "#ff9500" if value in ["/", "*", "-", "+", "="] else "#3c4043"

        button = tk.Button(
            button_frame,
            text=value,
            font=("Arial", 20, "bold"),
            bg=color,
            fg="white",
            activebackground="#5f6368",
            activeforeground="white",
            bd=0,
            command=command
        )

        button.grid(
            row=row_index,
            column=col_index,
            sticky="nsew",
            padx=5,
            pady=5
        )

# Clear button
clear_button = tk.Button(
    window,
    text="CLEAR",
    font=("Arial", 15, "bold"),
    bg="#d9534f",
    fg="white",
    bd=0,
    command=clear
)

clear_button.pack(fill="x", padx=15, pady=10, ipady=8)

# Button sizing
for i in range(4):
    button_frame.grid_columnconfigure(i, weight=1)
    button_frame.grid_rowconfigure(i, weight=1)

# Run application
window.mainloop()
