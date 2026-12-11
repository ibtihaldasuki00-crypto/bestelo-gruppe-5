"""JSON-Kundenrepository und Produktsortiment."""
import csv, json
from pathlib import Path
from .kunden import Privatkunde, Geschaeftskunde, Verein, Kunde
from .produkte import Produkt
from .fehler import DatenfehlerError

KUNDENTYPEN = {"Privatkunde": Privatkunde, "Geschaeftskunde": Geschaeftskunde, "Verein": Verein}

def kunde_aus_dict(daten: dict) -> Kunde:
    try:
        typ = daten["typ"]
        klasse = KUNDENTYPEN[typ]
        werte = dict(daten)
        werte.pop("typ")
        if typ == "Privatkunde":
            kunde = klasse(werte["kundennummer"], werte["name"], werte["email"], werte["geburtsjahr"])
            kunde.stammkunde = werte.get("stammkunde", False)
        elif typ == "Geschaeftskunde":
            kunde = klasse(werte["kundennummer"], werte["name"], werte["email"],
                           werte["firmenname"], werte["ust_id"], werte.get("zahlungsziel_tage", 14))
        else:
            kunde = klasse(werte["kundennummer"], werte["name"], werte["email"], werte["registernummer"])
            kunde.gemeinnuetzig = werte.get("gemeinnuetzig", True)
        return kunde
    except (KeyError, TypeError, ValueError) as exc:
        raise DatenfehlerError(f"Kundendaten ungültig: {exc}") from exc

class KundenRepository:
    def __init__(self, pfad):
        self.pfad = Path(pfad)
        self._kunden: dict[int, Kunde] = {}

    def hinzufuegen(self, kunde: Kunde) -> None:
        if kunde.kundennummer in self._kunden:
            raise ValueError(f"Kundennummer {kunde.kundennummer} existiert bereits")
        self._kunden[kunde.kundennummer] = kunde

    def holen(self, kundennummer: int) -> Kunde:
        return self._kunden[kundennummer]

    def alle(self) -> list[Kunde]:
        return sorted(self._kunden.values(), key=lambda k: k.kundennummer)

    def naechste_kundennummer(self) -> int:
        return max(self._kunden, default=999) + 1

    def __len__(self) -> int:
        return len(self._kunden)

    def __contains__(self, kundennummer: int) -> bool:
        return kundennummer in self._kunden

    def sichern(self) -> None:
        self.pfad.parent.mkdir(parents=True, exist_ok=True)
        with self.pfad.open("w", encoding="utf-8") as datei:
            json.dump([k.als_dict() for k in self.alle()], datei, ensure_ascii=False, indent=2)

    def laden(self) -> int:
        if not self.pfad.exists():
            return 0
        try:
            with self.pfad.open(encoding="utf-8") as datei:
                daten = json.load(datei)
            if not isinstance(daten, list):
                raise ValueError("JSON muss eine Liste enthalten")
            geladen = {}
            for eintrag in daten:
                kunde = kunde_aus_dict(eintrag)
                if kunde.kundennummer in geladen:
                    raise ValueError("Doppelte Kundennummer")
                geladen[kunde.kundennummer] = kunde
            self._kunden = geladen
            return len(self._kunden)
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError, DatenfehlerError) as exc:
            if isinstance(exc, DatenfehlerError):
                raise
            raise DatenfehlerError(f"Kundendatei konnte nicht geladen werden: {exc}") from exc

class Sortiment:
    def __init__(self, produkte=None):
        self._produkte = list(produkte or [])

    @classmethod
    def aus_csv(cls, pfad=None):
        if pfad is None:
            pfad = Path(__file__).parent / "daten" / "produkte.csv"
        with open(pfad, encoding="utf-8", newline="") as datei:
            return cls([Produkt.aus_csv_zeile(z) for z in csv.DictReader(datei)])

    def holen(self, artikelnummer: str) -> Produkt:
        for produkt in self._produkte:
            if produkt.artikelnummer == artikelnummer:
                return produkt
        raise KeyError(artikelnummer)

    def alle(self) -> list[Produkt]:
        return list(self._produkte)

    def __len__(self) -> int:
        return len(self._produkte)

    def __iter__(self):
        return iter(self._produkte)
