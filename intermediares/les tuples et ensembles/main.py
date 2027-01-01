# Tuple : ordonné et NON modifiable
point = (3, 4)
x, y = point                      # déballage
print(x, y, point.count(3), point.index(4))

# Ensemble (set) : non ordonné, sans doublons
a = {1, 2, 3, 3}
b = {3, 4, 5}
print(a)                          # {1, 2, 3}
print("union        :", a | b)
print("intersection :", a & b)
print("différence   :", a - b)
print("symétrique   :", a ^ b)

a.add(10)
a.discard(99)                     # pas d'erreur si absent
print(a)

# Compréhensions
carres = [n * n for n in range(10) if n % 2 == 0]
longueurs = {mot: len(mot) for mot in ("python", "java", "c")}
initiales = {mot[0] for mot in ("ana", "alex", "bob")}
print(carres, longueurs, initiales)
