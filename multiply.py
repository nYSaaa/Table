from tkinter import *
from tkinter.ttk import *

window = Tk()
window.title("Multiplication Tables")

title = Label(window, text = "Multiplication Table")
title.grid(row=0, column=0, padx=20, pady=20)
number = Label(window, text = "Number")
number.grid(row=1, column=0, padx=20)
enter = Entry(window)
enter.grid(row = 1, column=2, padx=20)

def Generate():
    m = int(enter.get())
    for i in range(11):
        tables = ""
        tables += str(m) + "     x     " + str(i) + "     =     " + str(m * i) + "\n"
    label.configure(text= tables)

label = Label(window)
label.grid(row = 3, column= 1, pady=20)
ViewTable = Button(window, text = "View Table", command=Generate)
ViewTable.grid(row = 2, column=2, padx=20)

window.mainloop()