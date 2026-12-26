# PW-09-006 · завд. 13–15 · вікно з цитатою та автором
# Цифрова майстерня 9.10 «Програміст інтерфейсів» · Python 3 + tkinter
import tkinter

window = tkinter.Tk()
window.title("Вікно і напис")
window.geometry("900x200+40+80")

label1 = tkinter.Label(window, text="Людина, яка в XXI столітті не вмітиме користуватись комп’ютером,\n"
                                    "буде подібна людині ХХ століття, що не вміє ні писати, ні читати.",
                       font=("Arial", 12), pady=20)
label1.pack()
label2 = tkinter.Label(window, text="Академік В. М. Глушков", font=("Arial", 12, "italic"), fg="navy")
label2.pack()

window.mainloop()
