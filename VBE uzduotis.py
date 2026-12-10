with open("Duomenis.txt", "r") as f:
    n = int(f.readline())

    max_duomenys=[]
    visos_komandos = []
    visi_laikai = []
    duomenys = []
    klausimai = []

    for i in range(n):
        eilute = f.readline()
        dalys = eilute.split()
        uzduotis = dalys[0]
        komandu_skaicius = int(dalys[1])
        klausimai.append(uzduotis)

        eilutes_laikai = []
        for j in range(komandu_skaicius):
            komanda = dalys[2 + j * 2]
            if komanda not in visos_komandos:
                visos_komandos.append(komanda)
            laikas = float(dalys[3 + j * 2])
            eilutes_laikai.append(laikas)
        visi_laikai.append(eilutes_laikai)
        max_duomenys.append(eilute)

        duomenys.append((uzduotis, visos_komandos, visi_laikai))
maximumas = 0.0
for klausimas in visi_laikai:
    for klausimo_laikas in klausimas:
        if klausimo_laikas > maximumas:
            maximumas=klausimo_laikas

sunkus_klausimai = []
for kiekis in range(len(visi_laikai)):
    if maximumas in visi_laikai[kiekis]:
        sunkus_klausimai.append(klausimai[kiekis])

suma = 0
komandu_stats = []
for komandisnininkai in visos_komandos:
    kiekis = 0
    suma = 0.0
    for l in range(len(max_duomenys)):
        for g in range(len(max_duomenys[l])):
            if komandisnininkai == max_duomenys[l][g]:
                kiekis += 1
                suma += float(max_duomenys[l][g + 1])
    komandu_stats.append((komandisnininkai, kiekis, suma))    
print(komandu_stats)

print(f"{maximumas:.1f}")
print(" ".join(sunkus_klausimai))
for komanda, kiekis, suma in komandu_stats:
    print(f"{komanda} {kiekis} {suma}")







