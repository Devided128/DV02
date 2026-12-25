
# Generator nahodnych cisel

import random

print("=== GENERATOR NAHODNYCH CISEL ===")

# Zadani rozsahu
minimum = int(input("Zadej nejmensi cislo: "))
maximum = int(input("Zadej nejvetsi cislo: "))

# Zadani poctu cisel
pocet = int(input("Kolik cisel chces vygenerovat? "))

# Kontrola hodnot
if minimum > maximum:
    print("Neplatny rozsah!")

elif pocet < 1:
    print("Pocet cisel musi byt alespon 1!")

else:
    print("\nVygenerovana cisla:")

    # Generovani nahodnych cisel
    for i in range(pocet):
        cislo = random.randint(minimum, maximum)
        print(f"{i + 1}. {cislo}")

print("\nKonec programu!")
