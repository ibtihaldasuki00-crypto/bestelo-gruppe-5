"""Produktmodell und CSV-Import."""
import csv
from pathlib import Path

MWST_SAETZE = {"Lebensmittel": 0.07, "Getränke": 0.19, "Bücher": 0.07,
               "Kaffee": 0.19, "Sonstiges": 0.19}

class Produkt:
    def __init__(self, artikelnummer: str, bezeichnung: str, nettopreis: float, kategorie: str):
        self.artikelnummer = artikelnummer
        self.bezeichnung = bezeichnung
        self.nettopreis = nettopreis
        self.kategorie = kategorie

    @property
    def artikelnummer(self) -> str:
        return self._artikelnummer

    @artikelnummer.setter
    def artikelnummer(self, wert: str) -> None:
        wert = str(wert).strip()
        if not wert.startswith("P-") or len(wert) < 3:
            raise ValueError("Artikelnummer muss mit P- beginnen")
        self._artikelnummer = wert

    @property
    def bezeichnung(self) -> str:
        return self._bezeichnung

    @bezeichnung.setter
    def bezeichnung(self, wert: str) -> None:
        wert = str(wert).strip()
        if not wert:
            raise ValueError("Bezeichnung darf nicht leer sein")
        self._bezeichnung = wert

    @property
    def nettopreis(self) -> float:
        return self._nettopreis

    @nettopreis.setter
    def nettopreis(self, wert: float) -> None:
        if not isinstance(wert, (int, float)) or wert <= 0:
            raise ValueError("Nettopreis muss größer als 0 sein")
        self._nettopreis = float(wert)

    @property
    def kategorie(self) -> str:
        return self._kategorie

    @kategorie.setter
    def kategorie(self, wert: str) -> None:
        wert = str(wert).strip()
        if wert not in MWST_SAETZE:
            raise ValueError("Unbekannte Kategorie")
        self._kategorie = wert

    @property
    def mwst_satz(self) -> float:
        return MWST_SAETZE[self.kategorie]

    @property
    def mwst_betrag(self) -> float:
        return round(self.nettopreis * self.mwst_satz, 2)

    @property
    def bruttopreis(self) -> float:
        return round(self.nettopreis + self.mwst_betrag, 2)

    @classmethod
    def aus_csv_zeile(cls, zeile: dict):
        return cls(zeile["artikelnummer"], zeile["bezeichnung"],
                   float(zeile["nettopreis"]), zeile["kategorie"])

    @classmethod
    def aus_csv_datei(cls, pfad=None):
        if pfad is None:
            pfad = Path(__file__).parent / "daten" / "produkte.csv"
        with open(pfad, encoding="utf-8", newline="") as datei:
            return [cls.aus_csv_zeile(z) for z in csv.DictReader(datei)]

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Produkt):
            return NotImplemented
        return self.artikelnummer == other.artikelnummer

    def __hash__(self) -> int:
        return hash(self.artikelnummer)

    def __lt__(self, other):
        if not isinstance(other, Produkt):
            return NotImplemented
        return self.nettopreis < other.nettopreis

    def __str__(self) -> str:
        return f"{self.bezeichnung} ({self.artikelnummer})"
