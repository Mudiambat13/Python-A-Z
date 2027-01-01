# Palindrome (on ignore la casse, les espaces et la ponctuation)
texte = input("Entrez un texte : ")

nettoye = "".join(c.lower() for c in texte if c.isalnum())

if nettoye == nettoye[::-1]:
    print("C'est un palindrome")
else:
    print("Ce n'est pas un palindrome")
