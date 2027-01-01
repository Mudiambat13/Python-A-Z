# Nombre premier
n = int(input("Entrez un nombre entier : "))

premier = n >= 2
for diviseur in range(2, int(n ** 0.5) + 1 if n >= 2 else 2):
    if n % diviseur == 0:
        premier = False
        break

print(n, "est premier" if premier else "n'est pas premier")
