# Сума парних (підручник, завдання 9, с. 128)
import random
n = 10
a = []
for i in range(n):
    a.append(random.randint(1, 50))
s = 0
for j in range(n):
    if a[j] % 2 == 0:
        s += a[j]
print(a)
print('Сума парних елементів:', s)
