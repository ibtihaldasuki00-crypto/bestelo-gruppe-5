"""HTTP-API für Bestelo."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator
from .kunden import Privatkunde
from .repository import KundenRepository, Sortiment

from .bestellungen import Bestellung
from .produkte import Produkt
from .fehler import BesteloError, ZahlungAbgelehntError

app = FastAPI(title="Bestelo API", version="2.0")
kunden = KundenRepository(__import__("pathlib").Path(__file__).parent / "daten" / "kunden.json")
try:
    kunden.laden()
except BesteloError:
    pass
if len(kunden) == 0:
    kunden.hinzufuegen(Privatkunde(1001, "Anna Müller", "anna@example.com", 1995))
    kunden.hinzufuegen(Privatkunde(1002, "Ben Schmidt", "ben@example.com", 1988))
    kunden.hinzufuegen(Privatkunde(1003, "Clara Beispiel", "clara@example.com", 1992))
sortiment = Sortiment.aus_csv()
bestellungen: dict[str, Bestellung] = {}

class PrivatkundeEingabe(BaseModel):
    kundennummer: int = Field(ge=1000)
    name: str = Field(min_length=1)
    email: str
    geburtsjahr: int = Field(ge=1900, le=2100)
    stammkunde: bool = False

class PositionEingabe(BaseModel):
    artikelnummer: str
    menge: int = Field(ge=1)

class BestellungEingabe(BaseModel):
    kundennummer: int = Field(ge=1000)
    positionen: list[PositionEingabe] = Field(min_length=1)

@app.get("/produkte")
def produkte_anzeigen():
    return [{"artikelnummer": p.artikelnummer, "bezeichnung": p.bezeichnung,
             "nettopreis": p.nettopreis, "kategorie": p.kategorie,
             "mwst_satz": p.mwst_satz, "bruttopreis": p.bruttopreis} for p in sortiment]

@app.get("/kunden")
def kunden_anzeigen():
    return [k.als_dict() for k in kunden.alle()]

@app.get("/kunden/{kundennummer}")
def kunde_anzeigen(kundennummer: int):
    try:
        return kunden.holen(kundennummer).als_dict()
    except KeyError:
        raise HTTPException(status_code=404, detail=f"Kunde {kundennummer} nicht gefunden")

@app.post("/kunden", status_code=201)
def kunde_anlegen(eingabe: PrivatkundeEingabe):
    if eingabe.kundennummer in kunden:
        raise HTTPException(status_code=409, detail="Kundennummer existiert bereits")
    try:
        kunde = Privatkunde(eingabe.kundennummer, eingabe.name, eingabe.email, eingabe.geburtsjahr)
        kunde.stammkunde = eingabe.stammkunde
        kunden.hinzufuegen(kunde)
        kunden.sichern()
        return kunde.als_dict()
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))

@app.post("/bestellungen", status_code=201)
def bestellung_anlegen(eingabe: BestellungEingabe):
    try:
        kunde = kunden.holen(eingabe.kundennummer)
    except KeyError:
        raise HTTPException(status_code=404, detail=f"Kunde {eingabe.kundennummer} nicht gefunden")
    bestellung = Bestellung(kunde)
    try:
        for pos in eingabe.positionen:
            try:
                produkt = sortiment.holen(pos.artikelnummer)
            except KeyError:
                raise HTTPException(status_code=404, detail=f"Produkt {pos.artikelnummer} nicht gefunden")
            bestellung.hinzufuegen(produkt, pos.menge)
        bestellung.abschliessen()
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    bestellungen[bestellung.bestellnummer] = bestellung
    return {"bestellnummer": bestellung.bestellnummer, "kundennummer": kunde.kundennummer,
            "status": bestellung.status, "netto": bestellung.netto_summe,
            "rabattsatz": bestellung.rabattsatz, "brutto": bestellung.brutto_summe,
            "positionen": [{"artikelnummer": p.produkt.artikelnummer, "menge": p.menge} for p in bestellung.positionen]}

@app.get("/bestellungen/{bestellnummer}")
def bestellung_anzeigen(bestellnummer: str):
    if bestellnummer not in bestellungen:
        raise HTTPException(status_code=404, detail=f"Bestellung {bestellnummer} nicht gefunden")
    b = bestellungen[bestellnummer]
    return {"bestellnummer": b.bestellnummer, "kundennummer": b.kunde.kundennummer,
            "status": b.status, "netto": b.netto_summe, "brutto": b.brutto_summe}
