from   tkinter import *

window=Tk()
window.title("Length Converter")
window.geometry("600x500")

def convert_length():
    try:
        inches = float(entry_inch.get())
        cm = inches * 2.54
        result_label.config(text=f"Length in Centimeters: {cm:.2f} cm")
    except ValueError:
        result_label.config(text="Please enter a valid number")
        
label=Label(window, text="Enter Length in Inches:")
label.pack(pady=5)

entry_inch=Entry(window)
entry_inch.pack(pady=5)

result_label=Label(window, text="")
result_label.pack(pady=5)

convert_btn=Button(window, text="Convert", command=convert_length)
convert_btn.pack(pady=20)

window.mainloop()