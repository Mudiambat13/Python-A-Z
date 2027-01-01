from dataclasses import dataclass
from typing import Optional, Protocol, TypeVar

T = TypeVar("T")


def premier(elements: list[T]) -> Optional[T]:
    return elements[0] if elements else None


class Forme(Protocol):              # typage structurel
    def aire(self) -> float: ...


@dataclass(frozen=True)
class Carre:
    cote: float

    def aire(self) -> float:
        return self.cote ** 2


def total(formes: list[Forme]) -> float:
    return sum(f.aire() for f in formes)


def decrire(commande: str) -> str:
    match commande.split():         # correspondance de motifs (3.10+)
        case ["aller", direction]:
            return f"On va vers {direction}"
        case ["prendre", *objets] if objets:
            return f"On prend : {', '.join(objets)}"
        case _:
            return "Commande inconnue"


print(premier([1, 2, 3]), premier([]))
print(total([Carre(2), Carre(3)]))
print(decrire("aller nord"), "|", decrire("prendre clé carte"))
