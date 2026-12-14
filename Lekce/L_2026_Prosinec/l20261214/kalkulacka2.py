cislo1 = float(input("Zadejte první číslo: "))
cislo2 = float(input("Zadejte druhé číslo: "))
operace = input("Zadejte operaci (+, -, *, /, //): ").strip()

match operace:
    case "+" | "plus":
        print(f"\nVýsledek: {cislo1} + {cislo2} = {cislo1 + cislo2}")
    case "-" | "minus":
        print(f"\nVýsledek: {cislo1} - {cislo2} = {cislo1 - cislo2}")
    case "*" | "krat":
        print(f"\nVýsledek: {cislo1} * {cislo2} = {cislo1 * cislo2}")
    case "/" | "deleno":
        if cislo2 != 0:
            print(f"\nVýsledek: {cislo1} / {cislo2} = {cislo1 / cislo2}")
        else:
            print("\nChyba: Nulou nelze dělit!")
    case "//":
        if cislo2 != 0:
            print(f"\nVýsledek: {cislo1} // {cislo2} = {cislo1 // cislo2}")
        else:
            print("\nChyba: Nulou nelze dělit!")
    case _:
        print("\nNeplatná operace!")