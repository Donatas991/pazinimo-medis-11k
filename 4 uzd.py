with open("pazymiai.txt", "r") as f:
    pazymiai = f.read()

pazymiai_skaiciai = [int(x) for x in pazymiai.split()]

# 1 var
# pazymiai_skaiciai = pazymiai.split()  
# sarasas = []  
# for pazymis in pazymiai_skaiciai:
#     sarasas.append(int(pazymis))
# 2 var
# pazymiai_skaiciai = pazymiai.split() 
# pazymiai_skaiciai= list(map(int, pazymiai_skaiciai))


# 2 uzd

kiekis = len(pazymiai_skaiciai)
suma = sum(pazymiai_skaiciai)
maziausias = min(pazymiai_skaiciai)
didziausias = max(pazymiai_skaiciai)


x =  0 
for x in pazymiai_skaiciai:
    if x == 10:
        x += 1

#  4 uzd procentai
p = 0
for p in pazymiai_skaiciai:
    if p >= 8:
        p += 1
kiek_astuntuku = p / kiekis * 100


# 3 uzd tiesine paieska
pirm_ketv = -1
for i in range(kiekis):
    if pazymiai[i] == 4:
        pirm_ketv = i
        break
# sukuriu saraša ir į saraša sudedama visu uzduociu atsakymai
eilutes = []
eilutes.append("Ataskaita") 
eilutes.append("pazimiu kiekis: {kiekis}")
eilutes.append("pažimių Suma, {suma}")
eilutes.append("pažimių maximumas , {didziausias}")
eilutes.append("pažimių minimumas, {maziausias}")
eilutes.append("desimtuku skaicius, {x} ")
eilutes.append("desimtuku skaicius, {kiek_astuntuku}")
eilutes.append("kada pasirodo pirmas ketvirtukas, {pirm_ketv}")
# \n pakeičia eilute tai pagal sias eilutes sujungia ir jas atskiria enteriu

ataskaita = "\n".join(eilutes)  + "\n"
# atidaromas saras su "a" ir irašoma ataskaita

with open("ataskaita.txt", "a") as f:
    f.write(ataskaita)

