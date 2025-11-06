class Bil:
    def __init__(self, merke, modell, aar):
        self.merke = merke
        self.modell = modell
        self.aar = aar

    def beskrivelse(self):
        return f"{self.aar} {self.merke} {self.modell}"
    
    def funksjon(self):
        return "Bilens spesifikke funksjon"
    
class Elbil(Bil):
    def __init__(self, merke, modell, aar, batterikapasitet):
        super().__init__(merke, modell, aar)
        self.batterikapasitet = batterikapasitet  # i kWh

    def beskrivelse(self):
        return super().beskrivelse() + f" med batterikapasitet på {self.batterikapasitet} kWh"
    
    def funksjon2(self):
        return "Elbilens spesifikke funksjon"

print("Bil: ")
print(dir(Bil))
print("\nElbil: ")
print(dir(Elbil))

min_bil = Bil("Toyota", "Corolla", 2020)
min_elbil = Elbil("Tesla", "Model 3", 2021, 75)

min_bil.funksjon()
min_elbil.funksjon()
min_elbil.funksjon2()

print(min_bil.beskrivelse())
print(min_elbil.beskrivelse())