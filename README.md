# Bestelo – Shop-System

**Hochschule Ludwigshafen · Programmieren 2 · WS 2026/27**  
**Projektgruppe 5**

## 1. Projektbeschreibung

Bestelo ist ein Python-basiertes Shopsystem, das in zwei Phasen entwickelt wurde.

In Phase 1 entstand das grundlegende Shopsystem mit Kunden, Produkten und Bestellungen.

In Phase 2 habe ich das bestehende System eigenständig erweitert. Dazu gehören neue Rabattregeln, Zahlungsmethoden, ein Warenkorb, eine JSON-Datenhaltung und eine REST-API mit FastAPI.

## 2. Aufgabenverteilung

### Phase 1

Die ursprüngliche Aufgabenverteilung in Phase 1:

| Person | Aufgabenbereich |
|---|---|
| Ibtihal | Rolle 1 und 5: Kunde, Privatkunde, Konsolen-Demo, UML, README und Integration |
| Fadi | Rolle 2 und 3: Geschäftskunde, Verein, Produkt und CSV-Import |
| Denis | Rolle 4: Bestellposition und Bestellung |

### Phase 2

**Bearbeitung und Umsetzung: Ibtihal**

Die Erweiterung und Integration der Phase-2-Funktionen sowie die dazugehörige Dokumentation und Tests habe ich eigenständig durchgeführt.

## 3. Projektstruktur

```text
bestelo-gruppe-5/
│
├── bestelo/
│   ├── __init__.py
│   ├── __main__.py
│   ├── kunden.py
│   ├── produkte.py
│   ├── bestellungen.py
│   ├── rabatte.py
│   ├── zahlung.py
│   ├── fehler.py
│   ├── warenkorb.py
│   ├── repository.py
│   ├── api.py
│   ├── gutscheine.py
│   └── daten/
│       ├── produkte.csv
│       └── kunden.json
│
├── tests/
│   ├── test_setup.py
│   ├── test_kunden.py
│   ├── test_produkte.py
│   ├── test_bestellungen.py
│   ├── test_rabatte.py
│   ├── test_zahlung.py
│   ├── test_warenkorb.py
│   ├── test_repository.py
│   ├── test_api.py
│   ├── test_gutscheine.py
│   └── test_integration.py
│
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

## 4. Technologien

- Python 3.10+
- pytest
- FastAPI
- Uvicorn
- HTTPX
- JSON
- CSV
- Git und GitHub

## 5. Installation und Start

Alle Befehle werden im Hauptverzeichnis des Projekts ausgeführt.

### Abhängigkeiten installieren

```bash
python -m pip install -r requirements.txt
```

### Konsolen-Demo starten

```bash
python -m bestelo
```

### Tests ausführen

```bash
python -m pytest
```

### API starten

```bash
uvicorn bestelo.api:app --reload
```

Die automatische API-Dokumentation ist anschließend unter folgender Adresse erreichbar:

`http://127.0.0.1:8000/docs`

## 6. Funktionen

### Phase 1 – Grundfunktionen

- Verwaltung verschiedener Kundentypen
- Verwaltung von Produkten
- CSV-Import von Produktdaten
- Erstellung und Verwaltung von Bestellungen
- Berechnung von Netto-, Mehrwertsteuer- und Bruttobeträgen
- Konsolen-Demo

### Phase 2 – Erweiterungen

- Austauschbare Rabattregeln
- Mengenrabatt und Auswahl des besten Rabatts
- Zahlungsmethoden für Rechnung und Kreditkarte
- Eigene Fehlerklassen mit einer gemeinsamen Basisklasse
- Warenkorb mit Mengenverwaltung
- Speicherung und Laden von Kunden- und Produktdaten
- Repository zur Datenverwaltung
- REST-API mit FastAPI

### Zusätzliche Erweiterung – Gutscheine

Als zusätzliche Funktion habe ich eine Gutscheinfunktion umgesetzt. Sie erweitert das Shopsystem um die Möglichkeit, Gutscheincodes zu verwalten und einzulösen.

## 7. Geschäftsregeln

- Jede Bestellung verwendet eine Rabattregel.
- Der Mengenrabatt beträgt standardmäßig 4 % ab zehn Artikeln.
- Bei mehreren anwendbaren Rabattregeln wird der höchste Rabatt verwendet. Rabatte werden nicht addiert.
- Die Mehrwertsteuer wird entsprechend dem rabattierten Betrag berechnet.
- Eine Bestellung kann nur in den dafür vorgesehenen Statusübergängen geändert und bezahlt werden.
- Bei Rechnungszahlungen gilt ein Höchstbetrag von 5.000,00 €.
- Bei Kreditkartenzahlungen fällt eine Gebühr von 1,5 % an.
- Im Zahlungsbeleg werden nur die letzten vier Ziffern der Kreditkartennummer angezeigt.
- Wird dasselbe Produkt mehrfach in den Warenkorb gelegt, wird die Menge addiert.
- Nach einer Bestellung wird der Warenkorb geleert.
- Ein leerer Warenkorb kann nicht bestellt werden.

## 8. REST-API

Die API stellt sechs Endpunkte bereit:

| Methode | Endpunkt | Beschreibung |
|---|---|---|
| GET | `/produkte` | Alle Produkte abrufen |
| GET | `/kunden` | Alle Kunden abrufen |
| GET | `/kunden/{kundennummer}` | Einen Kunden abrufen |
| POST | `/kunden` | Einen Kunden anlegen |
| POST | `/bestellungen` | Eine Bestellung erstellen |
| GET | `/bestellungen/{bestellnummer}` | Eine Bestellung abrufen |

Die API basiert auf FastAPI. Die automatische Dokumentation ist über `/docs` erreichbar.

## 9. UML-Klassendiagramm

```mermaid
classDiagram
    Kunde <|-- Privatkunde
    Kunde <|-- Geschaeftskunde
    Geschaeftskunde <|-- Verein

    Bestellung "1" *-- "0..*" Bestellposition
    Bestellposition --> Produkt

    Bestellung --> Rabattregel
    Rabattregel <|-- Kundenrabatt
    Rabattregel <|-- Mengenrabatt
    Rabattregel <|-- BesterRabatt

    Bestellung --> Zahlungsmittel
    Zahlungsmittel <|-- Rechnung
    Zahlungsmittel <|-- Kreditkarte

    Warenkorb --> Produkt
    Repository --> Kunde
    Repository --> Produkt
    Repository --> Bestellung

    API --> Repository
```

## 10. Tests und Qualitätssicherung

Für die Überprüfung der Funktionen verwende ich pytest.

Die Tests decken folgende Bereiche ab:

- Kunden und Kundentypen
- Produkte
- Bestellungen
- Rabattberechnungen
- Zahlungsmethoden
- Warenkorb
- Repository und Datenspeicherung
- API-Endpunkte
- Gutscheine
- Integration der einzelnen Komponenten

Die Tests lassen sich mit folgendem Befehl ausführen:

```bash
python -m pytest
```

## 11. KI-Einsatz

Ich habe KI genutzt, um einzelne Fragen zu klären und Vorschläge für die Erweiterung des Projekts zu prüfen.

Die Vorschläge habe ich mit der Aufgabenstellung und meinem Code verglichen. Übernommen habe ich nur Inhalte, die fachlich gepasst haben und nachvollziehbar waren.

Die Entscheidungen und die Verantwortung für das Projekt liegen bei mir.

## 12. Fazit

In Phase 2 habe ich das bestehende Bestelo-System eigenständig erweitert und die neuen Funktionen integriert. Das Ergebnis verbindet die ursprünglichen Shop-Funktionen mit zusätzlichen Rabatt- und Zahlungsmöglichkeiten, einem Warenkorb, einer Datenhaltung und einer REST-API.
