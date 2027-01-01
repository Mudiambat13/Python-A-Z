# Un nombre est-il dans un intervalle ?
debut = float(input("Début de l'intervalle : "))
fin = float(input("Fin de l'intervalle : "))
x = float(input("Nombre à vérifier : "))

if debut > fin:
    debut, fin = fin, debut

if debut <= x <= fin:
    print(x, "est dans l'intervalle")
else:
    print(x, "est hors de l'intervalle")
