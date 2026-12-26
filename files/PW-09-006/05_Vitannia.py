# PW-09-006 · завд. 28 · кнопка «Привіт» відкриває вікно повідомлення
# Цифрова майстерня 9.10 «Програміст інтерфейсів» · Python 3 + tkinter
import tkinter
import tkinter.messagebox

window = tkinter.Tk()
window.title("Вітання")

def button_click():
    tkinter.messagebox.showinfo("Відповідь", "Hello Again!")

label1 = tkinter.Label(window, text="Hello World!", font=("Arial", 16), padx=40, pady=10)
label1.pack()
button1 = tkinter.Button(window, text="Привіт", font=("Arial", 12), command=button_click)
button1.pack(pady=10)

window.mainloop()
