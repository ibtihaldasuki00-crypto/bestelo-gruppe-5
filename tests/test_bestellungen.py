import json

import pytest

from fastapi.testclient import TestClient

from bestelo.kunden import Privatkunde, Geschaeftskunde, Verein

from bestelo.produkte import Produkt

from bestelo.bestellungen import Bestellung, Bestellposition

from bestelo.rabatte import Rabattregel, KundenRabatt, Mengenrabatt, BesterRabatt

from bestelo.zahlung import Rechnung, Kreditkarte, Zahlungsmittel

from bestelo.fehler import *

from bestelo.warenkorb import Warenkorb

from bestelo.repository import KundenRepository, Sortiment, kunde_aus_dict

from bestelo import api

def kunde():
    k=Privatkunde(1001," Anna ","anna@example.com",1995); k.stammkunde=True; return k

def wasser():
    return Produkt("P-1001","Mineralwasser",7.5,"Getränke")

def test_position_calculations():
    pos=Bestellposition(wasser(),2)
    assert pos.netto==15 and pos.mwst==2.85 and pos.brutto==17.85

def test_position_invalid_quantity():
    with pytest.raises(ValueError): Bestellposition(wasser(),0)

def test_order_add_and_sum():
    b=Bestellung(kunde()); b.hinzufuegen(wasser(),2)
    assert b.netto_summe==15 and b.stueckzahl==2

def test_order_default_discount():
    b=Bestellung(kunde()); b.hinzufuegen(wasser(),1)
    assert isinstance(b.rabattregel,KundenRabatt) and b.rabattsatz==0.02

def test_order_status_lock():
    b=Bestellung(kunde()); b.hinzufuegen(wasser()); b.abschliessen()
    with pytest.raises(BestellstatusError): b.hinzufuegen(wasser())

def test_order_close_empty():
    with pytest.raises(BestellstatusError): Bestellung(kunde()).abschliessen()
