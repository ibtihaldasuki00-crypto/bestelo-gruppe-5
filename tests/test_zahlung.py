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

def test_payment_protocol():
    assert isinstance(Rechnung(),Zahlungsmittel) and isinstance(Kreditkarte("A","1234567812345678"),Zahlungsmittel)

def test_invoice_receipt():
    assert Rechnung(30).bezahlen(79.66)=="Rechnung über 79.66 €, zahlbar innerhalb von 30 Tagen"

def test_invoice_limit():
    with pytest.raises(ZahlungAbgelehntError): Rechnung().bezahlen(5000.01)

def test_card_fee():
    assert Kreditkarte("A","4111 1111 1111 4242").gebuehr(102.82)==1.54

def test_card_receipt():
    assert Kreditkarte("A","4111111111114242").bezahlen(102.82)=="Kreditkarte **** 4242: 104.36 € belastet"

def test_card_invalid():
    with pytest.raises(ValueError): Kreditkarte("A","123")

def test_pay_requires_closed():
    with pytest.raises(BestellstatusError): Bestellung(kunde()).bezahlen(Rechnung())

def test_pay_sets_status():
    b=Bestellung(kunde()); b.hinzufuegen(wasser()); b.abschliessen()
    b.bezahlen(Rechnung()); assert b.status=="bezahlt"

def test_pay_twice_rejected():
    b=Bestellung(kunde()); b.hinzufuegen(wasser()); b.abschliessen(); b.bezahlen(Rechnung())
    with pytest.raises(BestellstatusError): b.bezahlen(Rechnung())
