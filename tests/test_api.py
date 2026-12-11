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

def test_api_products():
    c=TestClient(api.app); data=c.get("/produkte").json()
    assert len(data)==6 and data[0]["bezeichnung"]=="Kaffee" and data[0]["bruttopreis"]==9.52

def test_api_customer_found():
    c=TestClient(api.app); assert c.get("/kunden/1001").status_code==200

def test_api_customer_missing():
    c=TestClient(api.app); assert c.get("/kunden/4711").status_code==404

def test_api_post_customer_duplicate():
    c=TestClient(api.app)
    payload={"kundennummer":1001,"name":"X","email":"x@example.com","geburtsjahr":1990}
    assert c.post("/kunden",json=payload).status_code==409

def test_api_post_customer_validation():
    c=TestClient(api.app)
    payload={"kundennummer":12,"name":"X","email":"bad","geburtsjahr":1990}
    assert c.post("/kunden",json=payload).status_code==422

def test_api_post_order():
    c=TestClient(api.app)
    resp=c.post("/bestellungen",json={"kundennummer":1001,"positionen":[{"artikelnummer":"P-1001","menge":1}]})
    assert resp.status_code==201 and resp.json()["status"]=="abgeschlossen"

def test_api_unknown_product():
    c=TestClient(api.app)
    resp=c.post("/bestellungen",json={"kundennummer":1001,"positionen":[{"artikelnummer":"P-9999","menge":1}]})
    assert resp.status_code==404
