#Napisati program koji generira kvadratnu matricu dimenzija 7x7.
#Elementi su nasumični brojevi od 1 do 9
#Zatim napisati program koji računa zbroj elemenata na rubovima matrice.

import random

n = 7
matrica = [[random.randint(1, 9)
    for _ in range(n)] for _ in range(n)]

print(" Matrica :")
for red in matrica:
    print(red)

zbroj_rubova = sum(matrica[i][j]
    for i in range(n)
    for j in range(n) if i == 0 or i == n-1 or j == 0 or j == n-1)

print("Zbroj elemenata na rubovima matrice je: " , zbroj_rubova)
