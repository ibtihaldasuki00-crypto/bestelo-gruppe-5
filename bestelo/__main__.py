"""Konsolen-Demo: python -m bestelo."""
from pathlib import Path
from .kunden import Privatkunde, Geschaeftskunde
from .produkte import Produkt
from .bestellungen import Bestellung
from .rabatte import BesterRabatt, KundenRabatt, Mengenrabatt
from .zahlung import Kreditkarte, Rechnung
from .repository import KundenRepository
from .warenkorb import Warenkorb

def main() -> None:
    anna = Privatkunde(1001, "Anna Müller", "anna@example.com", 1995)
    anna.stammkunde = True
    wasser = Produkt("P-2001", "Mineralwasser", 7.50, "Getränke")
    regeln = BesterRabatt([KundenRabatt(), Mengenrabatt()])
    korb = Warenkorb()
    korb.hinzufuegen(wasser, 12)
    b = korb.bestellen(anna, regeln)
    print(f"Nettosumme: {b.netto_summe:.2f} €")
    print(f"Rabatt: {b.rabatt_betrag:.2f} €")
    print(f"MwSt.: {b.mwst_betrag:.2f} €")
    print(f"Brutto: {b.brutto_summe:.2f} €")
    b.abschliessen()
    print(b.bezahlen(Kreditkarte("Anna Müller", "4111 1111 1111 4242")))

    firma = Geschaeftskunde(1002, "Ben Schmidt", "ben@schmidt-it.de",
                            "Schmidt IT GmbH", "DE123456789", 30)
    kaffee = Produkt("P-3001", "Kaffee", 69.01, "Kaffee")
    phase1 = Bestellung(firma)
    phase1.hinzufuegen(kaffee, 1)
    phase1.abschliessen()
    print(phase1.bezahlen(Rechnung(30)))

    repo = KundenRepository(Path(__file__).parent / "daten" / "kunden.json")
    repo._kunden = {1001: anna, 1002: firma, 1003: Privatkunde(1003, "Clara", "clara@example.com", 1992)}
    repo.sichern()
    geladen = KundenRepository(repo.pfad)
    anzahl = geladen.laden()
    print(f"{anzahl} Kunden gespeichert und wieder geladen")

if __name__ == "__main__":
    main()
