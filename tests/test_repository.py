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

def test_repository_save_load(tmp_path):
    r=KundenRepository(tmp_path/"kunden.json"); r.hinzufuegen(kunde()); r.sichern()
    r2=KundenRepository(tmp_path/"kunden.json"); assert r2.laden()==1 and 1001 in r2

def test_repository_missing_file(tmp_path):
    assert KundenRepository(tmp_path/"none.json").laden()==0

def test_repository_duplicate(tmp_path):
    r=KundenRepository(tmp_path/"k.json"); r.hinzufuegen(kunde())
    with pytest.raises(ValueError): r.hinzufuegen(kunde())

def test_repository_bad_json(tmp_path):
    p=tmp_path/"bad.json"; p.write_text("{",encoding="utf-8")
    with pytest.raises(DatenfehlerError): KundenRepository(p).laden()

def test_repository_next_number(tmp_path):
    r=KundenRepository(tmp_path/"k.json"); assert r.naechste_kundennummer()==1000
    r.hinzufuegen(kunde()); assert r.naechste_kundennummer()==1002

def test_sortiment():
    s=Sortiment.aus_csv(); assert len(s)==6 and s.holen("P-1001").bezeichnung=="Kaffee"
