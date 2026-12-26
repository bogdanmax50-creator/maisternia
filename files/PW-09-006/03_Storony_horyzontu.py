# PW-09-006 · завд. 21 · кнопки, розміщені pack(side=…)
# Цифрова майстерня 9.10 «Програміст інтерфейсів» · Python 3 + tkinter
import tkinter
from tkinter import TOP, BOTTOM, RIGHT, LEFT

window = tkinter.Tk()
window.title("Сторони горизонту")
window.geometry("420x260")

button1 = tkinter.Button(window, text="Північ", width=10)
button1.pack(side=TOP)
button2 = tkinter.Button(window, text="Південь", width=10)
button2.pack(side=BOTTOM)
button3 = tkinter.Button(window, text="Захід", width=10)
button3.pack(side=LEFT)
button4 = tkinter.Button(window, text="Схід", width=10)
button4.pack(side=RIGHT)

window.mainloop()
