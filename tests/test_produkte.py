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

def test_product_prices():
    p=wasser(); assert p.mwst_satz==0.19 and p.bruttopreis==8.93

def test_product_invalid_article():
    with pytest.raises(ValueError): Produkt("X1","x",1,"Kaffee")

def test_product_invalid_price():
    with pytest.raises(ValueError): Produkt("P-1","x",0,"Kaffee")

def test_product_invalid_category():
    with pytest.raises(ValueError): Produkt("P-1","x",1,"Unbekannt")

def test_product_hash_and_equal():
    p=wasser(); q=Produkt("P-1001","Andere",2,"Kaffee")
    assert p==q and len({p,q})==1

def test_product_csv():
    assert len(Produkt.aus_csv_datei())==6
