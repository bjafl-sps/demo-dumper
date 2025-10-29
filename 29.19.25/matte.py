def legg_sammen(a, b):
    return a + b

def multipliser(a: int | float, b: int | float) -> int | float:
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Begge argumentene må være av typen int eller float")
    return a * b


def main():
    print("--- Produkt av to tall ---")
    while True:
        try:
            tallA = float(input("Skriv inn tall A: "))
            tallB = float(input("Skriv inn tall B: "))
            resultat = multipliser(tallA, tallB)
            print(f"Produktet av {tallA} og {tallB} er {resultat}")
            break
        except ValueError:
            print("Ugyldig input. Vennligst skriv inn tall.")

if __name__ == "__main__":
    main()