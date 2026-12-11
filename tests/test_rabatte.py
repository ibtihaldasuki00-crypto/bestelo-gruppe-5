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

def test_abstract_discount():
    with pytest.raises(TypeError): Rabattregel()

def test_quantity_discount_boundary():
    b=Bestellung(kunde()); b.hinzufuegen(wasser(),9)
    r=Mengenrabatt(); assert r.rabattsatz(b)==0
    b.hinzufuegen(wasser()); assert r.rabattsatz(b)==0.04

def test_quantity_discount_invalid():
    with pytest.raises(ValueError): Mengenrabatt(0,.04)

def test_best_discount_max_only():
    b=Bestellung(kunde()); b.hinzufuegen(wasser(),12)
    r=BesterRabatt([KundenRabatt(),Mengenrabatt()])
    assert r.rabattsatz(b)==0.04 and r.rabatt_betrag(b)==3.6

def test_best_discount_empty():
    with pytest.raises(ValueError): BesterRabatt([])
