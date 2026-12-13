
# Kalkulacka veku

print("=== KALKULACKA VEKU ===")

# Zadani udaju
jmeno = input("Jak se jmenujes? ")
rok_narozeni = int(input("V jakem roce ses narodil? "))

# Aktualni rok
aktualni_rok = 2026

# Vypocet veku
vek = aktualni_rok - rok_narozeni

# Vypis vysledku
if vek < 0:
    print("Zadal jsi neplatny rok narozeni!")

else:
    print(f"Ahoj {jmeno}!")
    print(f"Je ti priblizne {vek} let.")

print("Konec programu!")
