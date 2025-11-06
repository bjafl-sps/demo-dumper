import random

class Person:
    def __init__(self, navn, alder):
        self._navn = navn # private attribute
        self._alder = alder
        self._id = self._generate_id()

    def _generate_id(self): # private method
        return random.randint(1000, 9999)
    
    @property
    def id(self):
        """Public read-only property for den private ID-en."""
        return self._id
    
    # MERK: Ingen setter for id, siden den er ment å være read-only

    @property
    def navn(self):
        """Public property for navnet."""
        return self._navn
    
    @navn.setter
    def navn(self, value):
        """Public setter for navnet."""
        self._navn = value

    @property
    def alder(self):
        """Public property for alder med getter og setter."""
        return self._alder
    
    @alder.setter
    def alder(self, value):
        """Setter for alder med validering."""
        if not isinstance(value, int) or value < 0:
            raise ValueError("Alder må være et positivt heltall.")
        self._alder = value

    def get_id(self):
        """Public metode for å få tilgang til den private ID-en.
        
        Alternativ måte å få tilgang til den private ID-en utenfor klassen.
        Det er bedre / mer 'clean' å bruke property-decorator for dette.
        """
        return self._id
    
    def set_navn(self, value):
        """Public metode for å sette den private navnet.

        Alternativ måte å sette den private navnet utenfor klassen. Det er bedre
        / mer 'clean' å bruke property-decorator og setter-decorator for dette.
        """
        self._navn = value

    def __str__(self):
        return f"Person(ID: {self._id}, Navn: {self._navn}, Alder: {self._alder})"

person1 = Person("Alice", 30)

print("Person 1:")
print(person1)
person1.alder = 31
print("Etter å ha oppdatert alder:")
print(person1)

print("Nå prøver vi å sette en ugyldig alder (-1):")
try:
    person1.alder = -1
except ValueError as e:
    print("Error:", e)
