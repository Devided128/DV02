#Vizitka

krestni_jmeno = input("Zadejte své křestní jméno: ").strip()
prijmeni = input("Zadejte své příjmení: ").strip()
trida = input("Zadejte svou třídu: ").strip().upper()

cele_jmeno = f"{krestni_jmeno} {prijmeni}".upper()
login = f"{prijmeni.lower()}.{krestni_jmeno.lower()}"
email = f"{login}@skola.cz"
pocet_pismen = len(krestni_jmeno) + len(prijmeni)


print("\n" + "=" * 38)
print(f"{'ŠKOLNÍ VIZITKA':^40}")
print("=" * 38)
print(f"{'Jméno a příjmení:':<20}{cele_jmeno}")
print(f"{'Třída:':<20}{trida}")
print(f"{'Školní login:':<20}{login}")
print(f"{'Školní email:':<20}{email}")
print(f"{'Počet písmen:':<20}{pocet_pismen}")
print(f"{'=' * 38}")