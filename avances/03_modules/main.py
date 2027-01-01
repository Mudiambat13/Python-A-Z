import math
import random
from collections import Counter
from datetime import date, timedelta

from outils import est_premier, slugifier     # notre propre paquet

print(math.sqrt(16), math.pi)
random.seed(1)
print(random.choice(["a", "b", "c"]))
print(date.today() + timedelta(days=30))
print(Counter("abracadabra").most_common(2))
print(slugifier("Les Modules en Python !"))
print([n for n in range(30) if est_premier(n)])

# pip et environnements virtuels :
#   python -m venv .venv
#   source .venv/bin/activate      (Windows : .venv\Scripts\activate)
#   pip install -r requirements.txt
