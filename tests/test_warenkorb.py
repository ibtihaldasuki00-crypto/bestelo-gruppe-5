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

def test_cart_collection():
    c=Warenkorb(); p=wasser(); c.hinzufuegen(p,2); c.hinzufuegen(p,3)
    assert len(c)==1 and p in c and c.stueckzahl==5 and list(c)==[p]

def test_cart_order_clears():
    c=Warenkorb(); p=wasser(); c.hinzufuegen(p,2); b=c.bestellen(kunde())
    assert b.stueckzahl==2 and len(c)==0

def test_cart_empty_error():
    with pytest.raises(WarenkorbLeerError): Warenkorb().bestellen(kunde())
