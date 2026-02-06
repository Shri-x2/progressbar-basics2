from tkinter import *

screen = Tk()
screen.title("Menu Bar Example")
screen.geometry("800x900")
screen.resizable(True, True)
screen.attributes("-toolwindow", True)
screen.configure(bg="lightblue", border = "10", borderwidth = 5, relief = "ridge")

f1 = Frame(screen, bg="black", border = "10", borderwidth = 10, relief = "ridge", width=600, height=200)
f1.pack(pady=20)
Entry(f1, font=("Arial", 14), bg="white", fg = "black", show = "*").pack(pady=20, padx=20)
Button(f1, text="Submit", font=("Arial", 14), bg="green", fg = "white").pack(pady=40)
f2 = Frame(screen, bg="brown", border = "10", borderwidth = 10, relief = "ridge", width=200, height=200)
f2.pack(pady=20, side = BOTTOM, anchor = SE)

l = Listbox(f2, font=("Arial", 14), bg="white", fg = "black", width=20, height=10)
l.pack(pady=20, padx=20, side = LEFT, fill = "both")

s = Scrollbar(l, orient=VERTICAL)
l.insert(END, "Python")
for i in range(50):
    l.insert(i, f"Item {i+1}")

s.pack(side=RIGHT, fill=Y)
s.config(command=l.yview)
screen.mainloop()