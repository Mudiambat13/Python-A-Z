# Compter les lettres et les chiffres
texte = input("Entrez un texte : ")

lettres = sum(c.isalpha() for c in texte)
chiffres = sum(c.isdigit() for c in texte)

print(f"Lettres : {lettres}, chiffres : {chiffres}")
