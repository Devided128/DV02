vek = int(input("Zadejte svůj věk: "))

if not (0 <= vek <= 120):
    print("Zadaný věk není platný. Věk musí být mezi 0 a 120.")
else:
    if vek < 6:
        kategorie = "předškolák"
        zakladni_cena = 50.0
    elif vek < 18:
        kategorie = "student"
        zakladni_cena = 150.0
    elif vek < 66:
        kategorie = "dospělý"
        zakladni_cena = 250.0
    else:
        kategorie = "senior"
        zakladni_cena = 140.0

    karta = input("Máte slevovou kartu? (ano/ne): ").strip().lower()
    cena_po_sleve = zakladni_cena * 0.8 if karta == "ano" else zakladni_cena

    print(f"Vaše kategorie: {kategorie}")
    print(f"Základní cena vstupného: {zakladni_cena:.2f} Kč")
    print(f"Cena po slevě: {cena_po_sleve:.2f} Kč")
