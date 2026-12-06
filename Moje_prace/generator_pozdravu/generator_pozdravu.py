
# Generator pozdravu

print("=== GENERATOR POZDRAVU ===")

# Zadani jmena
jmeno = input("Jak se jmenujes? ")

# Vyber pozdravu
print("\nVyber si pozdrav:")
print("1. Ahoj")
print("2. Cau")
print("3. Dobry den")

volba = input("Tvoje volba: ")

# Vypis pozdravu
if volba == "1":
    print(f"Ahoj, {jmeno}!")

elif volba == "2":
    print(f"Cau, {jmeno}!")

elif volba == "3":
    print(f"Dobry den, {jmeno}!")

else:
    print("Neplatna volba!")

print("Konec programu!")
