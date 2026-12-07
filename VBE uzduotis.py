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

for komandisnininkai in visos_komandos:
    for l in range(len(max_duomenys)):
        for g in range(len(max_duomenys[l])):
            if komandisnininkai == max_duomenys[l][g]:
                kiekis += 1
                suma = suma + int(max_duomenys[l][g + 1])
print(suma)
        





