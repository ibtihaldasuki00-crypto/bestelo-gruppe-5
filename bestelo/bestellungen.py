"""Bestellposition und Bestellungslogik."""
from .rabatte import KundenRabatt
from .fehler import BestellstatusError

class Bestellposition:
    def __init__(self, produkt, menge: int = 1):
        self._produkt = produkt
        self.menge = menge

    @property
    def produkt(self):
        return self._produkt

    @property
    def menge(self) -> int:
        return self._menge

    @menge.setter
    def menge(self, wert: int) -> None:
        if not isinstance(wert, int) or wert < 1:
            raise ValueError("Menge muss mindestens 1 sein")
        self._menge = wert

    @property
    def netto(self) -> float:
        return round(self.produkt.nettopreis * self.menge, 2)

    @property
    def mwst(self) -> float:
        return round(self.netto * self.produkt.mwst_satz, 2)

    @property
    def brutto(self) -> float:
        return round(self.netto + self.mwst, 2)

    def __str__(self) -> str:
        return f"{self.menge} × {self.produkt.bezeichnung} à {self.produkt.nettopreis:.2f} € = {self.netto:.2f} €"


class Bestellung:
    _naechste_nummer = 1
    def __init__(self, kunde, rabattregel=None):
        self._nummer = Bestellung._naechste_nummer
        Bestellung._naechste_nummer += 1
        self._kunde = kunde
        self._positionen = []
        self._status = "offen"
        self._rabattregel = rabattregel if rabattregel is not None else KundenRabatt()

    @property
    def bestellnummer(self) -> str:
        return f"B-{self._nummer:04d}"

    @property
    def kunde(self):
        return self._kunde

    @property
    def positionen(self):
        return tuple(self._positionen)

    @property
    def status(self) -> str:
        return self._status

    @property
    def rabattregel(self):
        return self._rabattregel

    @property
    def stueckzahl(self) -> int:
        return sum(p.menge for p in self._positionen)

    @property
    def netto_summe(self) -> float:
        return round(sum(p.netto for p in self._positionen), 2)

    @property
    def rabattsatz(self) -> float:
        return self._rabattregel.rabattsatz(self)

    @property
    def rabatt_betrag(self) -> float:
        return self._rabattregel.rabatt_betrag(self)

    @property
    def mwst_betrag(self) -> float:
        return round(sum(p.mwst for p in self._positionen) * (1 - self.rabattsatz), 2)

    @property
    def brutto_summe(self) -> float:
        return round(self.netto_summe - self.rabatt_betrag + self.mwst_betrag, 2)

    def hinzufuegen(self, produkt, menge: int = 1) -> None:
        if self.status != "offen":
            raise BestellstatusError(f"{self.bestellnummer}: Nur offene Bestellungen können geändert werden")
        from .produkte import Produkt
        if not isinstance(produkt, Produkt):
            raise ValueError("Es muss ein Produkt hinzugefügt werden")
        for pos in self._positionen:
            if pos.produkt == produkt:
                pos.menge += menge
                return
        self._positionen.append(Bestellposition(produkt, menge))

    def abschliessen(self) -> None:
        if self.status == "offen":
            if not self._positionen:
                raise BestellstatusError(f"{self.bestellnummer}: Leere Bestellung kann nicht abgeschlossen werden")
            self._status = "abgeschlossen"

    def bezahlen(self, zahlungsmittel) -> str:
        if self.status != "abgeschlossen":
            raise BestellstatusError(f"{self.bestellnummer}: Nur abgeschlossene Bestellungen können bezahlt werden")
        beleg = zahlungsmittel.bezahlen(self.brutto_summe)
        self._status = "bezahlt"
        return beleg

    def __str__(self) -> str:
        return f"Bestellung {self.bestellnummer} ({self.status})"
