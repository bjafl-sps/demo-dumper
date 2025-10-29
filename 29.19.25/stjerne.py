def sum_liste(tall: list[int]) -> int:
    total = 0
    for t in tall:
        total += t
    return total

def sum(*tall: int, **kwargs) -> int:
    for key, value in kwargs.items():
        print(f"Ekstra argument: {key} = {value}")
    total = 0
    for t in tall:
        total += t
    return total

resultat1 = sum_liste([1, 2, 3, 4, 5])
resultat2 = sum(1, 2, 3, 4, 5, navn="Test", alder=30)

def foo(*args, **kwargs):
    print("Posisjonelle argumenter:", args)
    print("Nøkkelord-argumenter:", kwargs)

foo(10, 20, 30, navn="Ola", by="Oslo")

def bar(navn, alder):
    print(f"Navn: {navn}, Alder: {alder}")

dic = {'navn': 'Kari', 'alder': 25}

bar(**dic)

def produkt(a, b):
    return a * b

tall = (4, 5)
resultat3 = produkt(*tall)