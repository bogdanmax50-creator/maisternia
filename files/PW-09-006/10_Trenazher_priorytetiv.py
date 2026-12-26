# PW-09-006 · завд. 9–10, 40–44, 52 · зразок навчального проєкту: перемикачі, прапорці, кнопка, напис, вікно повідомлення
# Цифрова майстерня 9.10 «Програміст інтерфейсів» · Python 3 + tkinter
import tkinter
import tkinter.messagebox

# Бали активностей (за описом проєкту «Тренажер пріоритетів», мал. 10.3 підручника)
MAIN = {"навчання": 3, "спорт": 2, "творчість": 2, "гаджети": -2}
EXTRA = {"прибирання": 1, "прогулянка": 1, "домашні справи": 1, "читання": 1}

window = tkinter.Tk()
window.title("Тренажер пріоритетів")

main_var = tkinter.StringVar(value="гаджети")
extra_vars = {name: tkinter.IntVar() for name in EXTRA}

def balance():
    b = MAIN[main_var.get()]
    for name, var in extra_vars.items():
        if var.get() == 1:
            b = b + EXTRA[name]
    return b

def advice(b):
    if b < 0:
        return "Спробуйте додати щось корисне до свого дня"
    elif b < 3:
        return "Непогано, але можна краще"
    else:
        return "Супер! У вас збалансований день"

def calculate():
    b = balance()
    result["text"] = "Баланс дня: " + str(b)
    tkinter.messagebox.showinfo("Порада", advice(b))

tkinter.Label(window, text="Головна справа дня:", font=("Arial", 12, "bold")).grid(row=0, column=0, sticky="w", padx=10, pady=5)
for i, name in enumerate(MAIN):
    tkinter.Radiobutton(window, text=name, variable=main_var, value=name, font=("Arial", 12)).grid(row=i + 1, column=0, sticky="w", padx=20)
tkinter.Label(window, text="Додаткові справи:", font=("Arial", 12, "bold")).grid(row=0, column=1, sticky="w", padx=10, pady=5)
for i, name in enumerate(EXTRA):
    tkinter.Checkbutton(window, text=name, variable=extra_vars[name], font=("Arial", 12)).grid(row=i + 1, column=1, sticky="w", padx=20)
tkinter.Button(window, text="Розрахувати", font=("Arial", 12), command=calculate).grid(row=5, column=0, columnspan=2, pady=10)
result = tkinter.Label(window, text="Баланс дня: ?", font=("Arial", 14), fg="navy")
result.grid(row=6, column=0, columnspan=2, pady=5)

window.mainloop()
