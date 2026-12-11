"""Gutscheincodes als eigenständige Kür-Erweiterung."""
from dataclasses import dataclass
from datetime import date

from .rabatte import Rabattregel


class GutscheinUngueltigError(ValueError):
    """Der Gutscheincode ist abgelaufen oder die Bedingungen sind nicht erfüllt."""


@dataclass(frozen=True)
class Gutschein:
    code: str
    rabattsatz_wert: float
    gueltig_bis: date
    mindestbestellwert: float = 0.0

    def __post_init__(self) -> None:
        if not self.code or not self.code.strip():
            raise ValueError("Der Gutscheincode darf nicht leer sein.")
        if not 0 < self.rabattsatz_wert <= 0.50:
            raise ValueError("Der Gutscheinsatz muss zwischen 0 und 50 % liegen.")
        if self.mindestbestellwert < 0:
            raise ValueError("Der Mindestbestellwert darf nicht negativ sein.")

    def pruefen(self, bestellwert: float, heute: date | None = None) -> None:
        stichtag = heute or date.today()
        if stichtag > self.gueltig_bis:
            raise GutscheinUngueltigError("Der Gutschein ist abgelaufen.")
        if bestellwert < self.mindestbestellwert:
            raise GutscheinUngueltigError(
                f"Mindestbestellwert nicht erreicht: {self.mindestbestellwert:.2f} €."
            )


class GutscheinRabatt(Rabattregel):
    """Verwendet einen gültigen Gutschein als austauschbare Rabattstrategie."""

    def __init__(self, gutschein: Gutschein, heute: date | None = None) -> None:
        self.gutschein = gutschein
        self.heute = heute

    def rabattsatz(self, bestellung) -> float:
        self.gutschein.pruefen(bestellung.netto_summe, self.heute)
        return self.gutschein.rabattsatz_wert

    def beschreibung(self) -> str:
        return f"Gutschein {self.gutschein.code}"
