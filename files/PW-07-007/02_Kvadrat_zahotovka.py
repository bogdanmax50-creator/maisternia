# Квадрат із кольоровими сторонами (підручник, завдання 10, с. 223)
# Заготовка: допиши команди там, де стоїть «...»
import turtle
a = int(input('Довжина сторони (50–300): '))
h = int(input('Товщина пензлика (1–10): '))
turtle.shape('arrow')
turtle.width(h)
turtle.color('red')
turtle.forward(a)
turtle.left(90)
turtle.color('green')
# ... друга сторона
# ... третя сторона (колір 'blue')
# ... четверта сторона (колір 'orange')
