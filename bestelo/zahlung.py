"""Zahlungsmittel als Protocol sowie Rechnung und Kreditkarte."""
from typing import Protocol, runtime_checkable
from .fehler import ZahlungAbgelehntError

@runtime_checkable
class Zahlungsmittel(Protocol):
    def gebuehr(self, betrag: float) -> float: ...
    def bezahlen(self, betrag: float) -> str: ...

class Rechnung:
    HOECHSTBETRAG = 5000.00
    def __init__(self, zahlungsziel_tage: int = 14):
        if not isinstance(zahlungsziel_tage, int) or not 0 <= zahlungsziel_tage <= 60:
            raise ValueError("Zahlungsziel muss zwischen 0 und 60 Tagen liegen")
        self.zahlungsziel_tage = zahlungsziel_tage

    def gebuehr(self, betrag: float) -> float:
        return 0.0

    def bezahlen(self, betrag: float) -> str:
        if betrag > self.HOECHSTBETRAG:
            raise ZahlungAbgelehntError(f"Rechnungsbetrag über {self.HOECHSTBETRAG:.2f} € nicht möglich")
        return f"Rechnung über {betrag:.2f} €, zahlbar innerhalb von {self.zahlungsziel_tage} Tagen"

class Kreditkarte:
    GEBUEHRENSATZ = 0.015
    def __init__(self, karteninhaber: str, nummer: str):
        self.karteninhaber = str(karteninhaber).strip()
        ziffern = "".join(str(nummer).split())
        if len(ziffern) != 16 or not ziffern.isdigit():
            raise ValueError("Kreditkartennummer muss genau 16 Ziffern enthalten")
        self._nummer = ziffern

    @property
    def maskierte_nummer(self) -> str:
        return "**** " + self._nummer[-4:]

    def gebuehr(self, betrag: float) -> float:
        return round(betrag * self.GEBUEHRENSATZ, 2)

    def bezahlen(self, betrag: float) -> str:
        belastet = round(betrag + self.gebuehr(betrag), 2)
        return f"Kreditkarte {self.maskierte_nummer}: {belastet:.2f} € belastet"
