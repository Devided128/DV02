# Generator nahodnych tymu

import random

print("=== GENERATOR NAHODNYCH TYMU ===")

# Seznam pro ulozeni jmen
jmena = []

# Zadani jmen
while True:
    jmeno = input("Zadej jmeno (nebo Enter pro konec): ")

    if jmeno == "":
        break

    jmena.append(jmeno)

# Kontrola poctu jmen
if len(jmena) < 2:
    print("Musis zadat alespon 2 jmena!")

else:
    # Promichani jmen
    random.shuffle(jmena)

    # Zadani velikosti tymu
    velikost = int(input("Kolik lidi ma byt v jednom tymu? "))

    if velikost < 1:
        print("Velikost tymu musi byt alespon 1!")

    else:
        print("\n=== VYSLEDNE TYMY ===")

        # Rozdeleni do tymu
        cislo_tymu = 1

        for i in range(0, len(jmena), velikost):
            tym = jmena[i:i + velikost]

            print(f"Tym {cislo_tymu}: {', '.join(tym)}")

            cislo_tymu += 1

print("\nKonec programu!")