"""Eksempler på magiske metoder i Python.

Metoder som begynner og slutter med dobbel underscore (__) kalles
Magic Methods eller Dunder Methods (Double UNDERscore). Disse metodene
gir spesielle funksjonaliteter til klasser, som å definere hvordan objekter
oppfører seg i forskjellige situasjoner, for eksempel ved sammenligning,
konvertering til streng, eller når de brukes i innebygde funksjoner.

Mange av disse har en standard implementasjon, men de kan også overstyres
for å gi spesifikke oppførsel for brukerdefinerte klasser.

Les mer om magiske metoder her:
https://www.geeksforgeeks.org/python/dunder-magic-methods-python/
"""
class Person:
    def __init__(self, navn, alder):
        """Initialiserer en Person med navn og alder."""
        self.navn = navn
        self.alder = alder

    def __str__(self):
        """Returnerer en lesbar strengrepresentasjon av objektet."""
        return f"{self.navn}, {self.alder} år gammel"
    
    def __repr__(self):
        """Returnerer en detaljert strengrepresentasjon av objektet for debugging."""
        return f"Person(navn={self.navn!r}, alder={self.alder!r})"
    
    def __eq__(self, annen_person):
        """Sjekker om to Person-objekter er like basert på navn og alder.
        
        Defineres for å kunne sammenligne to Person-objekter med '==' operatoren.
        """
        return self.alder == annen_person.alder and self.navn == annen_person.navn
    
    def __gt__(self, annen_person):
        """Sjekker om denne personen er eldre enn en annen person.
        
        Defineres for å kunne bruke '>' operatoren mellom to Person-objekter.
        """
        return self.alder > annen_person.alder

    def __lt__(self, annen_person):
        """Sjekker om denne personen er yngre enn en annen person.

        Defineres for å kunne bruke '<' operatoren mellom to Person-objekter.
        """
        return self.alder < annen_person.alder
    
    
    def __ne__(self, annen_person):
        """Sjekker om to Person-objekter ikke er like basert på navn og alder.

        Defineres for å kunne sammenligne to Person-objekter med '!=' operatoren.
        """
        return not self.__eq__(annen_person)
    
    def __ge__(self, annen_person):
        """Sjekker om denne personen er eldre enn eller lik en annen person.
        
        Defineres for å kunne bruke '>=' operatoren mellom to Person-objekter.
        """
        return self.alder >= annen_person.alder
    
    def __le__(self, annen_person):
        """Sjekker om denne personen er yngre enn eller lik en annen person.

        Defineres for å kunne bruke '<=' operatoren mellom to Person-objekter.
        """
        return self.alder <= annen_person.alder
    
    def __hash__(self):
        """Gjør objektet hashable basert på navn og alder.
        
        Dette gjør at objektet kan brukes som nøkkel i dictionaries og i sett.
        """
        return hash((self.navn, self.alder))
    

person1 = Person("Alice", 30)
person2 = Person("Bob", 25)

bosted = {person1: "Oslo"}

print(person1)
print(bosted[person1])