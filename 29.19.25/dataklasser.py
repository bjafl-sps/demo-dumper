from dataclasses import dataclass

kontakt = {
    "fornavn": "Bob",
    "etternavn": "Sandnes",
    "telefon": 51265854,
    "mobil": 40392284,
    "adresse": "Langgata 1",
    "postnummer": 4306,
    "poststed": "Sandnes",
    "epost": "bob.sandnes@domene.no",
}

kontakt2 = {
    "fornavn": "Alice",
    "etternavn": "Hansen",
    "telefon": 22334455,
    "mobil": 99887766,
    "adresse": "Kortgata 2",
    "postnummer": 5000,
    "poststed": "Bergen",
    "e-post": "alice.hansen@domene.no",
}

kontakter = [kontakt, kontakt2]


# class Kontakt:
#     def __init__(
#         self, fornavn, etternavn, telefon, mobil, adresse, postnummer, poststed, epost
#     ):
#         self.fornavn = fornavn
#         self.etternavn = etternavn
#         self.telefon = telefon
#         self.mobil = mobil
#         self.adresse = adresse
#         self.postnummer = postnummer
#         self.poststed = poststed
#         self.epost = epost

@dataclass
class Kontakt:
    fornavn: str
    etternavn: str
    telefon: int
    epost: str 
    mobil: int | None = None
    adresse: str | None = None
    postnummer: int | None = None
    poststed: str | None = None

kontakt = Kontakt(
    fornavn="Bob",
    etternavn="Sandnes",
    telefon=51265854,
    mobil=40392284,
    adresse="Langgata 1",
    postnummer=4306,
    poststed="Sandnes",
    epost="bob.sandnes@domene.no",
)



if kontakt.mobil:
    print(f"Mobilnummeret til {kontakt.fornavn} er {kontakt.mobil}")


