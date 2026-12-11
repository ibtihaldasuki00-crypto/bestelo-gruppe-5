"""Austauschbare Rabattstrategien."""
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .bestellungen import Bestellung

class Rabattregel(ABC):
    @abstractmethod
    def rabattsatz(self, bestellung: "Bestellung") -> float:
        raise NotImplementedError

    @abstractmethod
    def beschreibung(self) -> str:
        raise NotImplementedError

    def rabatt_betrag(self, bestellung: "Bestellung") -> float:
        return round(bestellung.netto_summe * self.rabattsatz(bestellung), 2)

class KundenRabatt(Rabattregel):
    def rabattsatz(self, bestellung: "Bestellung") -> float:
        return bestellung.kunde.rabattsatz()

    def beschreibung(self) -> str:
        return "Kundenrabatt"

class Mengenrabatt(Rabattregel):
    def __init__(self, ab_stueck: int = 10, satz: float = 0.04):
        if not isinstance(ab_stueck, int) or ab_stueck < 1:
            raise ValueError("ab_stueck muss mindestens 1 sein")
        if not isinstance(satz, (int, float)) or not 0 <= satz < 1:
            raise ValueError("satz muss zwischen 0 und 1 liegen")
        self.ab_stueck = ab_stueck
        self.satz = float(satz)

    def rabattsatz(self, bestellung: "Bestellung") -> float:
        return self.satz if bestellung.stueckzahl >= self.ab_stueck else 0.0

    def beschreibung(self) -> str:
        return f"Mengenrabatt ab {self.ab_stueck} Stück"

class BesterRabatt(Rabattregel):
    def __init__(self, regeln: list[Rabattregel]):
        if not regeln:
            raise ValueError("Mindestens eine Rabattregel ist erforderlich")
        self.regeln = list(regeln)

    def rabattsatz(self, bestellung: "Bestellung") -> float:
        return max(regel.rabattsatz(bestellung) for regel in self.regeln)

    def beschreibung(self) -> str:
        return "Bester Rabatt aus: " + ", ".join(r.beschreibung() for r in self.regeln)
