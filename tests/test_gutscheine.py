from datetime import date

import pytest

from bestelo.bestellungen import Bestellung
from bestelo.gutscheine import Gutschein, GutscheinRabatt, GutscheinUngueltigError
from bestelo.kunden import Privatkunde
from bestelo.produkte import Produkt
from bestelo.rabatte import BesterRabatt, KundenRabatt, Mengenrabatt


def order_with_coffee() -> Bestellung:
    kunde = Privatkunde(1001, "Anna", "anna@example.com", 1995)
    kunde.stammkunde = True
    bestellung = Bestellung(kunde)
    bestellung.hinzufuegen(Produkt("P-1001", "Kaffee", 8.00, "Kaffee"), 2)
    return bestellung


def test_gueltiger_gutschein_als_rabattstrategie() -> None:
    gutschein = Gutschein("CAFE10", 0.10, date(2030, 12, 31), 10.00)
    regel = GutscheinRabatt(gutschein, date(2030, 1, 1))
    assert regel.rabattsatz(order_with_coffee()) == 0.10
    assert regel.beschreibung() == "Gutschein CAFE10"


def test_abgelaufener_gutschein_wird_abgelehnt() -> None:
    gutschein = Gutschein("ALT", 0.10, date(2025, 1, 1))
    with pytest.raises(GutscheinUngueltigError):
        GutscheinRabatt(gutschein, date(2026, 1, 1)).rabattsatz(order_with_coffee())


def test_mindestbestellwert_wird_geprueft() -> None:
    gutschein = Gutschein("MIN20", 0.15, date(2030, 12, 31), 20.00)
    with pytest.raises(GutscheinUngueltigError):
        GutscheinRabatt(gutschein, date(2030, 1, 1)).rabattsatz(order_with_coffee())


def test_gueltiger_gutschein_kann_bester_rabatt_sein() -> None:
    gutschein = Gutschein("CAFE10", 0.10, date(2030, 12, 31), 10.00)
    regel = BesterRabatt([
        KundenRabatt(),
        Mengenrabatt(),
        GutscheinRabatt(gutschein, date(2030, 1, 1)),
    ])
    assert regel.rabattsatz(order_with_coffee()) == 0.10


@pytest.mark.parametrize("rate", [0, -0.01, 0.51, 1.0])
def test_ungueltiger_gutscheinsatz(rate: float) -> None:
    with pytest.raises(ValueError):
        Gutschein("TEST", rate, date(2030, 12, 31))
