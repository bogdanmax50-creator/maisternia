# PW-09-006 · завд. 45 · цикл у обробнику: кількість слів (між словами один пропуск)
# Цифрова майстерня 9.10 «Програміст інтерфейсів» · Python 3 + tkinter
import tkinter
from tkinter import messagebox

window = tkinter.Tk()  # головне вікно
window.title("Кількість слів")
str_var = tkinter.StringVar()  # текст, який вводять у текстове поле

def button_click():
    s = 0
    z = " "
    st = str_var.get()
    k = len(st)
    for i in range(0, k):
        if z == st[i]:
            s = s + 1
    messagebox.showinfo("Результат", str(s + 1))

tkinter.Label(window, text="Введіть речення:", font=("Arial", 12)).pack(padx=20, pady=5)
tkinter.Entry(window, textvariable=str_var, width=40, font=("Arial", 12)).pack(padx=20)
tkinter.Button(window, text="Визначити", font=("Arial", 12), command=button_click).pack(pady=10)

window.mainloop()
