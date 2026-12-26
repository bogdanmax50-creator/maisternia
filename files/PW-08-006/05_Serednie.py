# Середнє (за мотивами завдання 8, с. 127)
import random
dani = []
for i in range(10):
    dani.append(round(random.uniform(9.0, 10.0), 1))
print('Результати експерименту:', dani)
print('Середнє значення:', round(sum(dani) / len(dani), 2))
