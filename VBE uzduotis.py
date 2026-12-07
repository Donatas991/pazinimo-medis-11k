with open("Duomenis.txt", "r") as f:
    n = int(f.readline())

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

        duomenys.append((uzduotis, komanda, laikas))
maximumas = 0.0
for klausimas in visi_laikai:
    for klausimo_laikas in klausimas:
        if klausimo_laikas > maximumas:
            maximumas=klausimo_laikas


sunkus_klausimai = []
for indeksas in range(len(visi_laikai)):
    if maximumas in visi_laikai[indeksas]:
        sunkus_klausimai.append(klausimai[indeksas])
print("sunkus klausimai yra:",  sunkus_klausimai)


        





