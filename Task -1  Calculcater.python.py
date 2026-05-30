#Real world of Calculater
import tkinter as tk
from tkinter import messagebox

# Function to add value to display
def click(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))

# Function to clear display
def clear():
    entry.delete(0, tk.END)

# Function to calculate result
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)

    except ZeroDivisionError:
        messagebox.showerror("Error", "Division by zero is not allowed")
        clear()

    except:
        messagebox.showerror("Error", "Invalid Input")
        clear()


# Main Window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

# Display
entry = tk.Entry(root, font=("Arial", 20), bd=10, relief=tk.RIDGE, justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Buttons
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('C', 4, 1), ('=', 4, 2), ('+', 4, 3)
]

for (text, row, col) in buttons:

    if text == 'C':
        btn = tk.Button(root, text=text, width=5, height=2,
                        command=clear)

    elif text == '=':
        btn = tk.Button(root, text=text, width=5, height=2,
                        command=calculate)

    else:
        btn = tk.Button(root, text=text, width=5, height=2,
                        command=lambda t=text: click(t))

    btn.grid(row=row, column=col, padx=5, pady=5)

root.mainloop()





       
