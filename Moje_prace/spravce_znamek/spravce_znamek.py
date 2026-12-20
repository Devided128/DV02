
# Spravce znamek

znamky = []

while True:
    print("\n=== SPRAVCE ZNAMEK ===")
    print("1. Pridat znamku")
    print("2. Zobrazit znamky")
    print("3. Vypocitat prumer")
    print("4. Ukoncit program")

    volba = input("Vyber moznost: ")

    # Pridani znamky
    if volba == "1":
        znamka = int(input("Zadej znamku (1-5): "))

        if znamka >= 1 and znamka <= 5:
            znamky.append(znamka)
            print("Znamka byla pridana!")
        else:
            print("Neplatna znamka!")

    # Zobrazeni znamek
    elif volba == "2":
        if len(znamky) == 0:
            print("Zatim nemas zadne znamky.")
        else:
            print("Tvoje znamky:")

            for i in range(len(znamky)):
                print(f"{i + 1}. {znamky[i]}")

    # Vypocet prumeru
    elif volba == "3":
        if len(znamky) == 0:
            print("Nejdříve pridej znamky.")
        else:
            prumer = sum(znamky) / len(znamky)
            print(f"Prumer znamek: {prumer:.2f}")

    # Ukonceni programu
    elif volba == "4":
        print("Program byl ukoncen.")
        break

    else:
        print("Neplatna volba!")
