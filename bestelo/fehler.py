class BesteloError(Exception):
    """Basisklasse für fachliche Bestelo-Fehler."""

class BestellstatusError(BesteloError):
    """Eine Bestellung kann im aktuellen Status nicht verändert werden."""

class KundeNichtGefundenError(BesteloError):
    """Ein Kunde wurde nicht gefunden."""

class ProduktNichtGefundenError(BesteloError):
    """Ein Produkt wurde nicht gefunden."""

class ZahlungAbgelehntError(BesteloError):
    """Ein Zahlungsmittel lehnt die Zahlung ab."""

class DatenfehlerError(BesteloError):
    """Gespeicherte Daten sind ungültig oder nicht lesbar."""

class WarenkorbLeerError(BesteloError):
    """Aus einem leeren Warenkorb kann keine Bestellung entstehen."""
