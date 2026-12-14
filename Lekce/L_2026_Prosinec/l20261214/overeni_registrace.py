jmeno = input("Zadejte své jméno: ").strip()
email = input("Zadejte svůj email: ").strip()
heslo = input("Zadejte své heslo: ").strip()

if not jmeno:
    print("\nNeplatná registrace: Jméno nesmí být prázdné.")
elif " " in jmeno:
    print("\nNeplatná registrace: Jméno nesmí obsahovat mezery.")
elif "@" not in email or "." not in email:
    print("\nNeplatná registrace: Email musí obsahovat '@' a '.'")
elif (delka := len(heslo)) < 8:
    print("\nNeplatná registrace: Heslo musí mít alespoň 8 znaků.")
elif jmeno.lower() in heslo.lower():
    print("\nNeplatná registrace: Heslo nesmí obsahovat jméno.")
else:
    print("\nRegistrace byla úspěšná!")
