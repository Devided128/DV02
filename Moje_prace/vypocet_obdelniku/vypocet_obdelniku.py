
# Vypocet obdelniku

print("=== VYPOCET OBDRELNIKU ===")

# Zadani stran
delka = float(input("Zadej delku obdelniku: "))
sirka = float(input("Zadej sirku obdelniku: "))

# Kontrola hodnot
if delka <= 0 or sirka <= 0:
    print("Strany musi byt vetsi nez 0!")

else:
    # Vypocet obsahu a obvodu
    obsah = delka * sirka
    obvod = 2 * (delka + sirka)

    print(f"Obsah obdelniku: {obsah}")
    print(f"Obvod obdelniku: {obvod}")

print("Konec programu!")
