# PW-09-006 · завд. 24 · колір вікна за клацанням лівою/правою кнопкою миші (bind)
# Цифрова майстерня 9.10 «Програміст інтерфейсів» · Python 3 + tkinter
import tkinter

window = tkinter.Tk()
window.title("Перетворення")
window.geometry("360x200")

def left_mouse(event):
    window["bg"] = "green"

def right_mouse(event):
    window["bg"] = "red"

window.bind("<Button-1>", left_mouse)
window.bind("<Button-3>", right_mouse)

window.mainloop()
