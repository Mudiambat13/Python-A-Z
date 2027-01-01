# Deviner un nombre entre 1 et 10
import random

secret = random.randint(1, 10)

while True:
    essai = int(input("Devinez le nombre (1 à 10) : "))
    if essai > secret:
        print("Trop grand")
    elif essai < secret:
        print("Trop petit")
    else:
        print("Bravo !")
        break
