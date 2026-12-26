# PW-09-006 · завд. 34 · текстове поле Entry + StringVar, повідомлення «Увага!»
# Цифрова майстерня 9.10 «Програміст інтерфейсів» · Python 3 + tkinter
import tkinter
import tkinter.messagebox

window = tkinter.Tk()
window.title("Нагадування")

str_var = tkinter.StringVar()

def button_click():
    tkinter.messagebox.showinfo("Увага!", "Сьогодні – " + str_var.get())

label1 = tkinter.Label(window, text="Введіть день тижня:", font=("Arial", 12))
label1.pack(padx=30, pady=5)
edit = tkinter.Entry(window, textvariable=str_var, font=("Arial", 12), bd=3)
edit.pack(padx=30)
button1 = tkinter.Button(window, text="Гаразд", font=("Arial", 12), command=button_click)
button1.pack(pady=10)

window.mainloop()
