#Kelímky


levy_kelimek = input("Zadejte obsah levého kelímku: ").strip()
pravy_kelimek = input("Zadejte obsah pravého kelímku: ").strip()

levy_kelimek, pravy_kelimek = pravy_kelimek, levy_kelimek = levy_kelimek, pravy_kelimek

print(f"Před výměnou: Levý kelímek obsahuje '{pravy_kelimek}', pravý kelímek obsahuje '{levy_kelimek}'")
print(f"po vyměně: Levý kelímek obsahuje '{levy_kelimek}', pravý kelímek obsahuje '{pravy_kelimek}'")
print(f"v levém kelímku je nyní: {levy_kelimek} a v pravém kelímku je nyní: {pravy_kelimek}")
