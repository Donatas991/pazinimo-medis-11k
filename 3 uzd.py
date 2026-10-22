
# 1 uzd prasome kad irasitu suma ir iskarto konvertuojama i skaicius
kaina1 = float(input("Pirmo uzsakymo kaina: "))
kaina2 = float(input("Antro uzsakymo kaina: "))
kaina3 = float(input("Trecio uzsakymo kaina: "))
kaina4 = float(input("Ketvirto uzsakymo kaina: "))
# apskaiciuojama suma suapvalinant iki 2 skaciu po kablelio

suma = kaina1 + kaina2 + kaina3 + kaina4
print(f"Suma: {suma:.2f}")

# 2 uzd padayginam kart 110% nes 100 + 10  ir padalyjam tarp zmoniu skaiciaus
su_arbatpinigiais = suma * 1.10
kiekvienas = su_arbatpinigiais / 4
print(f"arbatpinigiai {su_arbatpinigiais:.2f}")
print(f"Kiekvienas moka: {kiekvienas:.2f}")

# 3 uzd paskaiciuojube pvm
pvm = suma * 21 / 121
print(f"pvm yra{pvm:.2f}")


# 4 uzd: kartojame, kol ivedama tuscia eilute
kainos = []
while True:
    eilute = input("Iveskite uzsakymo kaina (palikite tuscia eilute kad uzbaigti)")
    if eilute == "":
        break
    # irasoma i lista ir paverciama float
    kainos.append(float(eilute)) 


kiekis = len(kainos)

if kiekis == 0:
    print("Uzsakymu nera.")
else:
    # 1 uzd
    suma = sum(kainos)
    print(f"Suma: {suma:.2f}")
    # 2 uzd
    su_arbatpinigiais = suma * 1.10
    kiekvienas = su_arbatpinigiais / 4
    print(f"arbatpinigiai {su_arbatpinigiais:.2f}")
    print(f"Kiekvienas moka: {kiekvienas:.2f}")

    # 3 uzd paskaiciuojube pvm
    pvm = suma * 21 / 121
    print(f"pvm yra{pvm:.2f}")
