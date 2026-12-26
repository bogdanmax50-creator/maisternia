# PW-09-006 · завд. 47–49а · шкала Scale: сума чисел від 0 до обраного
# Цифрова майстерня 9.10 «Програміст інтерфейсів» · Python 3 + tkinter
from tkinter import *

window = Tk()
window.title("Сума чисел")

var = IntVar()

def sel():
    n = var.get()
    s = 0
    for i in range(0, n + 1):
        s = s + i
    label["text"] = "Сума від 0 до " + str(n) + " = " + str(s)

scale = Scale(window, variable=var, orient=HORIZONTAL, length=300, from_=0, to=100, tickinterval=20)
scale.pack(padx=10, pady=5)
Button(window, text="Обчислити", command=sel).pack()
label = Label(window, text="Сума = ?", font=("Arial", 12))
label.pack(pady=5)

window.mainloop()
