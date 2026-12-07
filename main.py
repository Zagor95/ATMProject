# 1. Rečnik sa podacima korisnika
user = {
    "ime": "Aleksa",
    "pin": "1234",
    "rezervni_pin": "5678",
    "stanje": 30000
}

# 2. Provera PIN-a sa jednim dodatnim pokušajem
pin = input("Unesite PIN: ")

# glavni ili rezervni pin
if not (pin == user["pin"] or pin == user["rezervni_pin"]):
    print("Pogrešan PIN. Imate još jedan pokušaj.")
    pin = input("Unesite PIN: ")
    if not (pin == user["pin"] or pin == user["rezervni_pin"]):
        print("Kartica je blokirana.")
        exit()

print(f"Dobrodošli, {user['ime']}!")

# 3. Izbor stanja/uplate/isplate
option = input("Izaberite opciju (stanje, uplata, isplata): ").lower()

if option == "1":
    option = "stanje"
elif option == "2":
    option = "uplata"
elif option == "3":
    option = "isplata"

# 4. Stanje
if option == "stanje":
    print(f"Vaše stanje je: {user['stanje']} RSD")

# 5. Uplata
elif option == "uplata":
    sum = int(input("Unesite iznos za uplatu: "))
    if sum <= 0:
        print("Greška: iznos mora biti veći od 0.")
        exit()
    user["stanje"] = user["stanje"] + sum
    print(f"Uplaćeno: {sum} RSD. Novo stanje je: {user['stanje']} RSD")

# 6. Isplata
elif option == "isplata":
    sum = int(input("Unesite iznos za isplatu: "))
    if sum <= 0:
        print("Greška: iznos mora biti veći od 0.")
        exit()

    # apoeni od 1000+
    if sum % 1000 != 0:
        print("Greška: bankomat izdaje samo novčanice od 1000 RSD.")
        exit()

    # provizija 2%
    provizija = int(sum * 0.02)
    ukupno = sum + provizija

    if ukupno > user["stanje"]:
        print("Greška: nemate dovoljno sredstava (uključujući proviziju).")
    else:
        # iznost za vise od 2000
        if sum > 20000:
            check = input("Iznos je veći od 20000 RSD. Potvrdite (da, ne): ").lower()

            # Brojevi 1 i 2 se pretvaraju u reči
            if check == "1":
                check = "da"
            elif check == "2":
                check = "ne"

            if check != "da":
                print("Isplata otkazana.")
                exit()

        user["stanje"] = user["stanje"] - ukupno
        print(f"Isplaćeno: {sum} RSD. Provizija: {provizija} RSD.")
        print(f"Novo stanje je: {user['stanje']} RSD")

# 7. Poruka za nepostojecu opciju
else:
    print("Greška: izabrana opcija ne postoji.")