# PW-09-006 · завд. 43 · перемикачі Radiobutton з однією змінною, кнопка зафарбовує область
# Цифрова майстерня 9.10 «Програміст інтерфейсів» · Python 3 + tkinter
from tkinter import *

window = Tk()
window.title("Світлофор")

colour = StringVar()
colour.set("red")

def paint():
    area["bg"] = colour.get()
    label1["text"] = "Обрано: " + names[colour.get()]

names = {"red": "червоний", "yellow": "жовтий", "green": "зелений"}
Label(text="Оберіть сигнал світлофора:", font=("Arial", 12)).pack(anchor=W, padx=10, pady=5)
for value in ("red", "yellow", "green"):
    Radiobutton(text=names[value], variable=colour, value=value, font=("Arial", 12)).pack(anchor=W, padx=20)
Button(text="Зафарбувати", font=("Arial", 12), command=paint).pack(pady=5)
area = Label(width=20, height=4, bg="white", relief=SUNKEN)
area.pack(padx=10, pady=5)
label1 = Label(text="Обрано: —", font=("Arial", 12))
label1.pack(pady=5)

window.mainloop()
