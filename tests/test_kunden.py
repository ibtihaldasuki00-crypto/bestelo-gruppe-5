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

def test_kunde_name_email():
    k=kunde(); assert k.name=="Anna" and k.email=="anna@example.com"

def test_kunde_invalid_email():
    with pytest.raises(ValueError): Privatkunde(1001,"A","bad",1990)

def test_kunde_empty_name():
    with pytest.raises(ValueError): kunde().name=" "

def test_kunde_readonly_number():
    with pytest.raises(AttributeError): kunde().kundennummer=5

def test_kunde_equality():
    assert kunde()==Privatkunde(1001,"Other","o@x.de",1990)

def test_kunde_rabatt():
    assert kunde().rabattsatz()==0.02

def test_geschaeftskunde_ust():
    g=Geschaeftskunde(1002,"Ben","b@x.de","Firma","de 123 456 789")
    assert g.ust_id=="DE123456789" and g.rabattsatz()==0.03

def test_geschaeftskunde_invalid_ust():
    with pytest.raises(ValueError): Geschaeftskunde(1002,"Ben","b@x.de","Firma","DE123")

def test_verein_rabatt():
    v=Verein(1003,"Verein","v@x.de","VR 1234")
    assert v.rabattsatz()==0.05

def test_verein_not_nonprofit():
    v=Verein(1003,"Verein","v@x.de","VR 1234"); v.gemeinnuetzig=False
    assert v.rabattsatz()==0.02

def test_customer_dict_roundtrip():
    k=kunde(); assert kunde_aus_dict(k.als_dict()).als_dict()==k.als_dict()
