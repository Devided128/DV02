
# Textovy analyzator

print("=== TEXTOVY ANALYZATOR ===")

# Zadani textu
text = input("Zadej libovolny text: ")

# Rozdeleni textu na slova
slova = text.split()

# Pocitani samohlasek
samohlasky = "aeiouyáéěíóúůý"
pocet_samohlasek = 0

for znak in text.lower():
    if znak in samohlasky:
        pocet_samohlasek += 1

# Pocitani pismen
pocet_pismen = 0

for znak in text:
    if znak.isalpha():
        pocet_pismen += 1

# Nejdelší slovo
if len(slova) > 0:
    nejdelsi_slovo = max(slova, key=len)
else:
    nejdelsi_slovo = "Zadny text"

# Vypis vysledku
print("\n=== VYSLEDKY ANALYZY ===")
print(f"Pocet znaku: {len(text)}")
print(f"Pocet slov: {len(slova)}")
print(f"Pocet pismen: {pocet_pismen}")
print(f"Pocet samohlasek: {pocet_samohlasek}")
print(f"Nejdelsi slovo: {nejdelsi_slovo}")

print("\nAnalyza dokoncena!")
