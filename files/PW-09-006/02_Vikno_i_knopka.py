# PW-09-006 · завд. 17, 19–20 · напис із властивостями мал. 10.6 і кнопка
# Цифрова майстерня 9.10 «Програміст інтерфейсів» · Python 3 + tkinter
import tkinter

window = tkinter.Tk()
window.title("Вікно і кнопка")

label1 = tkinter.Label(window, text="Це ми хочемо бачити у вікні", width=30, height=3,
                       bg="blue", fg="yellow", font=("Arial", 24))
label1.pack()
button1 = tkinter.Button(window, text="Кнопка 1", font=("Arial", 14), padx=10, pady=5)
button1.pack()

window.mainloop()
