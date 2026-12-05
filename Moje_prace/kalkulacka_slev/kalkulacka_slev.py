
# Kalkulacka slev

print("=== KALKULACKA SLEV ===")

# Zadani ceny a slevy
cena = float(input("Zadej puvodni cenu: "))
sleva = float(input("Zadej slevu v procentech: "))

# Vypocet slevy
if cena < 0 or sleva < 0 or sleva > 100:
    print("Neplatne hodnoty!")

else:
    castka_slevy = cena * sleva / 100
    nova_cena = cena - castka_slevy

    print(f"Usetris: {castka_slevy:.2f} Kc")
    print(f"Nova cena: {nova_cena:.2f} Kc")

print("Konec programu!")
