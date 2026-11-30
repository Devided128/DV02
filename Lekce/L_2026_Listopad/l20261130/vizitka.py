# Vizitka
jmeno = input("Zadejte své jméno: ").strip()
prijmeni = input("Zadejte své příjmení: ").strip()
trida = input("Zadejte svou třídu: ").strip().upper()

cele_jmeno = f"{jmeno} {prijmeni}".upper()
login = f"{prijmeni.lower()}{jmeno[0].lower()}{trida.lower()}"
email = f"{login}@DV02.com"
pocet_pismen= len(jmeno) + len(prijmeni)

#Vykresleni vizitky
cara = "=" * 40
print("\n" + cara)
print(f"{'SKOLNI VIZITKA':^40}")
print(cara)
print(f"{'Jméno:':<20}{cele_jmeno}") 
print(f"{'Třída:':<20}{trida}")
print(f"{'Login:':<20}{login}")
print(f"{'Email:':<20}{email}")
print(f"{'Počet písmen:':<20}{pocet_pismen}")
print(cara)






