"""Warenkorb als Collection von Produkten und Mengen."""
from collections.abc import Collection, Iterator
from .fehler import WarenkorbLeerError
from .bestellungen import Bestellung

class Warenkorb(Collection):
    def __init__(self):
        self._positionen: dict[object, int] = {}

    def hinzufuegen(self, produkt, menge: int = 1) -> None:
        if not isinstance(menge, int) or menge < 1:
            raise ValueError("Menge muss mindestens 1 sein")
        self._positionen[produkt] = self._positionen.get(produkt, 0) + menge

    def entfernen(self, produkt) -> None:
        self._positionen.pop(produkt, None)

    def __contains__(self, produkt) -> bool:
        return produkt in self._positionen

    def __iter__(self) -> Iterator:
        return iter(self._positionen)

    def __len__(self) -> int:
        return len(self._positionen)

    @property
    def stueckzahl(self) -> int:
        return sum(self._positionen.values())

    def bestellen(self, kunde, rabattregel=None) -> Bestellung:
        if not self._positionen:
            raise WarenkorbLeerError("Der Warenkorb ist leer")
        bestellung = Bestellung(kunde, rabattregel)
        for produkt, menge in self._positionen.items():
            bestellung.hinzufuegen(produkt, menge)
        self._positionen.clear()
        return bestellung
