# Opérations : convertir des dollars en francs congolais
taux = float(input("Taux du jour (1 USD = ? CDF) : "))
usd = float(input("Montant en USD : "))

cdf = usd * taux
print(f"{usd:.2f} USD = {cdf:,.2f} CDF")
