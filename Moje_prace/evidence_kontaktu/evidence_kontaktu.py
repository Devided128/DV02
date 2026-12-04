
# Evidence kontaktu

kontakty = []

while True:
    print("\n=== EVIDENCE KONTAKTU ===")
    print("1. Pridat kontakt")
    print("2. Zobrazit kontakty")
    print("3. Vyhledat kontakt")
    print("4. Smazat kontakt")
    print("5. Ukoncit program")

    volba = input("Vyber moznost: ")

    # Pridani kontaktu
    if volba == "1":
        jmeno = input("Zadej jmeno: ")
        telefon = input("Zadej telefonni cislo: ")

        kontakt = {
            "jmeno": jmeno,
            "telefon": telefon
        }

        kontakty.append(kontakt)
        print("Kontakt byl pridan!")

    # Zobrazeni kontaktu
    elif volba == "2":
        if len(kontakty) == 0:
            print("Zatim nemas zadne kontakty.")

        else:
            print("\n=== TVOJE KONTAKTY ===")

            for i in range(len(kontakty)):
                print(f"{i + 1}. {kontakty[i]['jmeno']} - {kontakty[i]['telefon']}")

    # Vyhledani kontaktu
    elif volba == "3":
        hledane_jmeno = input("Zadej jmeno kontaktu: ")
        nalezeno = False

        for kontakt in kontakty:
            if kontakt["jmeno"].lower() == hledane_jmeno.lower():
                print(f"Nalezeno: {kontakt['jmeno']} - {kontakt['telefon']}")
                nalezeno = True

        if nalezeno == False:
            print("Kontakt nebyl nalezen.")

    # Smazani kontaktu
    elif volba == "4":
        if len(kontakty) == 0:
            print("Nemáš zadne kontakty.")

        else:
            for i in range(len(kontakty)):
                print(f"{i + 1}. {kontakty[i]['jmeno']}")

            cislo = int(input("Zadej cislo kontaktu ke smazani: "))

            if cislo >= 1 and cislo <= len(kontakty):
                kontakty.pop(cislo - 1)
                print("Kontakt byl smazan!")
            else:
                print("Neplatne cislo.")

    # Ukonceni programu
    elif volba == "5":
        print("Program byl ukoncen.")
        break

    else:
        print("Neplatna volba!")
