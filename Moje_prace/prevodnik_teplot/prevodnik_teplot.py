
# Prevodnik teplot

print("=== PREVODNIK TEPLOT ===")

print("1. Celsius na Fahrenheit")
print("2. Fahrenheit na Celsius")

volba = input("Vyber prevod: ")

# Zadani teploty
teplota = float(input("Zadej teplotu: "))

# Prevod Celsius na Fahrenheit
if volba == "1":
    vysledek = (teplota * 9 / 5) + 32
    print(f"Vysledna teplota: {vysledek:.2f} F")

# Prevod Fahrenheit na Celsius
elif volba == "2":
    vysledek = (teplota - 32) * 5 / 9
    print(f"Vysledna teplota: {vysledek:.2f} C")

else:
    print("Neplatna volba!")

print("Konec programu!")
