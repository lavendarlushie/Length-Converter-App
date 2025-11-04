import tkinter as tk

def add():
    try:
        result = float(entry1.get()) + float(entry2.get())
        result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Enter valid numbers!")

def subtract():
    try:
        result = float(entry1.get()) - float(entry2.get())
        result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Enter valid numbers!")

def multiply():
    try:
        result = float(entry1.get()) * float(entry2.get())
        result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Enter valid numbers!")

def divide():
    try:
        num2 = float(entry2.get())
        if num2 == 0:
            result_label.config(text="Cannot divide by zero!")
        else:
            result = float(entry1.get()) / num2
            result_label.config(text=f"Result: {result}")
    except ValueError:
        result_label.config(text="Enter valid numbers!")

root = tk.Tk()
root.title("Simple Calculator")
root.geometry("320x300")

tk.Label(root, text="Enter first number:").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack(pady=5)

tk.Label(root, text="Enter second number:").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack(pady=5)

tk.Button(root, text="Add (+)", width=15, command=add).pack(pady=5)
tk.Button(root, text="Subtract (-)", width=15, command=subtract).pack(pady=5)
tk.Button(root, text="Multiply (×)", width=15, command=multiply).pack(pady=5)
tk.Button(root, text="Divide (÷)", width=15, command=divide).pack(pady=5)

result_label = tk.Label(root, text="Result will appear here", font=("Arial", 11))
result_label.pack(pady=10)

root.mainloop()
