from tkinter import *
from tkinter.ttk import*
screen = Tk()
screen.title("Menu Bar Example")
screen.geometry("700x600")
screen.resizable(True, True)
screen.attributes("-toolwindow", True)
screen.configure(bg="lightblue", border = "10", borderwidth = 5, relief = "ridge")

menubar = Menu(screen)
menubar.config(bg="lightgrey", fg="black")
filemenu = Menu(menubar, tearoff=0)
menubar.add_cascade(label="File", menu=filemenu)
filemenu.add_command(label="Open")
filemenu.add_command(label="New")
filemenu.add_command(label="Save")
filemenu.add_separator()
filemenu.add_command(label="Exit", command=screen.quit)

spinbox = Spinbox(screen, from_=0, to=10, width=5)
spinbox.pack(pady=20, anchor = NW, side = "bottom")
p = Progressbar(screen, orient=VERTICAL, length=200, mode='determinate', value=50)

p.pack(pady=20, anchor = NW, side = "bottom")
Button(screen, text="Start", command=p.start).pack(pady=10, anchor = NW, side = "bottom")
Button(screen, text="Step", command=p.step).pack(pady=10, anchor = NW, side = "bottom")                   
screen.config(menu = menubar)
screen.mainloop()