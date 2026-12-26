# Результати тренувань (за мотивами завдання 3, с. 123–124)
import random
rekord = int(input('Введіть значення особистого рекорду '))
spysok = []
for i in range(10):
    spysok.append(random.randint(140, 200))
print('Спроби:', spysok)
for i in range(len(spysok)):
    if spysok[i] < rekord:
        spysok[i] = 0
print('Не нижче рекорду:', spysok)
