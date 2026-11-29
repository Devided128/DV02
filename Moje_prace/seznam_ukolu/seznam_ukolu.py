
# Seznam ukolu

# Seznam pro ukladani ukolu
ukoly = []

# Hlavni menu programu
while True:
    print("\n=== SEZNAM UKOLU ===")
    print("1. Pridat ukol")
    print("2. Zobrazit ukoly")
    print("3. Oznacit ukol jako splneny")
    print("4. Ukoncit program")

    volba = input("Vyber moznost: ")

    # Pridani noveho ukolu
    if volba == "1":
        novy_ukol = input("Zadej novy ukol: ")

        ukoly.append({
            "nazev": novy_ukol,
            "splneno": False
        })

        print("Ukol byl pridan!")

    # Zobrazeni vsech ukolu
    elif volba == "2":
        print("\n=== TVOJE UKOLY ===")

        if len(ukoly) == 0:
            print("Zatim nemas zadne ukoly.")

        else:
            for i in range(len(ukoly)):
                stav = "Splneno" if ukoly[i]["splneno"] else "Nesplneno"

                print(f"{i + 1}. {ukoly[i]['nazev']} - {stav}")

    # Oznaceni ukolu jako splneneho
    elif volba == "3":
        if len(ukoly) == 0:
            print("Nemuzes oznacit zadny ukol.")

        else:
            for i in range(len(ukoly)):
                print(f"{i + 1}. {ukoly[i]['nazev']}")

            cislo = int(input("Zadej cislo ukolu: "))

            if cislo >= 1 and cislo <= len(ukoly):
                ukoly[cislo - 1]["splneno"] = True
                print("Ukol byl oznacen jako splneny!")

            else:
                print("Neplatne cislo ukolu.")

    # Ukonceni programu
    elif volba == "4":
        print("Program byl ukoncen.")
        break

    else:
        print("Neplatna volba, zkus to znovu.")
