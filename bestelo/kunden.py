"""Kundenklassen für Bestelo."""
from datetime import date

class Kunde:
    def __init__(self, kundennummer: int, name: str, email: str):
        if not isinstance(kundennummer, int) or kundennummer < 1000:
            raise ValueError("Kundennummer muss mindestens 1000 sein")
        self._kundennummer = kundennummer
        self.name = name
        self.email = email

    @property
    def kundennummer(self) -> int:
        return self._kundennummer

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, wert: str) -> None:
        wert = str(wert).strip()
        if not wert:
            raise ValueError("Name darf nicht leer sein")
        self._name = wert

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, wert: str) -> None:
        wert = str(wert).strip()
        if not self.ist_gueltige_email(wert):
            raise ValueError("E-Mail ist ungültig")
        self._email = wert

    @staticmethod
    def ist_gueltige_email(email: str) -> bool:
        if not isinstance(email, str) or "@" not in email:
            return False
        lokal, _, domain = email.partition("@")
        return bool(lokal and "." in domain and not domain.startswith(".") and not domain.endswith("."))

    def begruessung(self) -> str:
        return f"Hallo {self.name}!"

    def rabattsatz(self) -> float:
        return 0.0

    def als_dict(self) -> dict:
        return {"typ": type(self).__name__, "kundennummer": self.kundennummer,
                "name": self.name, "email": self.email}

    def __str__(self) -> str:
        return f"Kunde {self.kundennummer}: {self.name} {self.email}"

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.kundennummer}, {self.name!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Kunde):
            return NotImplemented
        return self.kundennummer == other.kundennummer

    def __hash__(self) -> int:
        return hash(self.kundennummer)


class Privatkunde(Kunde):
    def __init__(self, kundennummer: int, name: str, email: str, geburtsjahr: int):
        super().__init__(kundennummer, name, email)
        self.geburtsjahr = geburtsjahr
        self.stammkunde = False

    @property
    def geburtsjahr(self) -> int:
        return self._geburtsjahr

    @geburtsjahr.setter
    def geburtsjahr(self, wert: int) -> None:
        if not isinstance(wert, int) or wert < 1900 or wert > date.today().year:
            raise ValueError("Geburtsjahr ist ungültig")
        self._geburtsjahr = wert

    def rabattsatz(self) -> float:
        return 0.02 if self.stammkunde else 0.0

    def als_dict(self) -> dict:
        daten = super().als_dict()
        daten.update({"geburtsjahr": self.geburtsjahr, "stammkunde": self.stammkunde})
        return daten


class Geschaeftskunde(Kunde):
    def __init__(self, kundennummer: int, name: str, email: str, firmenname: str,
                 ust_id: str, zahlungsziel_tage: int = 14):
        super().__init__(kundennummer, name, email)
        self.firmenname = firmenname
        self.ust_id = ust_id
        self.zahlungsziel_tage = zahlungsziel_tage

    @property
    def firmenname(self) -> str:
        return self._firmenname

    @firmenname.setter
    def firmenname(self, wert: str) -> None:
        wert = str(wert).strip()
        if not wert:
            raise ValueError("Firmenname darf nicht leer sein")
        self._firmenname = wert

    @property
    def ust_id(self) -> str:
        return self._ust_id

    @ust_id.setter
    def ust_id(self, wert: str) -> None:
        wert = "".join(str(wert).upper().split())
        if len(wert) != 11 or not wert.startswith("DE") or not wert[2:].isdigit():
            raise ValueError("USt-IdNr. muss DE gefolgt von 9 Ziffern sein")
        self._ust_id = wert

    @property
    def zahlungsziel_tage(self) -> int:
        return self._zahlungsziel_tage

    @zahlungsziel_tage.setter
    def zahlungsziel_tage(self, wert: int) -> None:
        if not isinstance(wert, int) or not 0 <= wert <= 60:
            raise ValueError("Zahlungsziel muss zwischen 0 und 60 Tagen liegen")
        self._zahlungsziel_tage = wert

    def begruessung(self) -> str:
        return f"Sehr geehrte Damen und Herren der {self.firmenname},"

    def rabattsatz(self) -> float:
        return 0.03

    def __str__(self) -> str:
        return f"Kunde {self.kundennummer}: {self.firmenname} (Ansprechpartner: {self.name})"

    def als_dict(self) -> dict:
        daten = super().als_dict()
        daten.update({"firmenname": self.firmenname, "ust_id": self.ust_id,
                      "zahlungsziel_tage": self.zahlungsziel_tage})
        return daten


class Verein(Kunde):
    def __init__(self, kundennummer: int, name: str, email: str, registernummer: str):
        super().__init__(kundennummer, name, email)
        self.registernummer = registernummer
        self.gemeinnuetzig = True

    @property
    def registernummer(self) -> str:
        return self._registernummer

    @registernummer.setter
    def registernummer(self, wert: str) -> None:
        wert = str(wert).strip()
        if len(wert) < 5 or not wert.upper().startswith("VR"):
            raise ValueError("Registernummer muss mit VR beginnen")
        self._registernummer = wert

    def begruessung(self) -> str:
        return f"An den Vorstand des Vereins {self.name}"

    def rabattsatz(self) -> float:
        return 0.05 if self.gemeinnuetzig else 0.02

    def als_dict(self) -> dict:
        daten = super().als_dict()
        daten.update({"registernummer": self.registernummer, "gemeinnuetzig": self.gemeinnuetzig})
        return daten
