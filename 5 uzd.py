# Draudziami slaptazodziai (lyginam su mazosiomis raidemis)
draudziami = ["123456", "qwerty", "slaptazodis"]

#  simboliai    
specialus = "!@#$%^&*()-_=+[]{};:,.<>?/|~"


def ivertink(slaptazodis):
    # 2 uzd: jei slaptazodis draudziamas, iskart 0 tasku
    if slaptazodis.lower() in draudziami:
        return 0

    balai = 0

    # 1  ilgis virs 10
    if len(slaptazodis) >= 10:
        balai += 1

    # 2  yra bent viena didzioji raide
    if any(s.isupper() for s in slaptazodis):
        balai += 1

    # 3 mazoji raide
    if any(s.islower() for s in slaptazodis):
        balai += 1

    # 4  yra bent vienas skaitmuo
    if any(s.isdigit() for s in slaptazodis):
        balai += 1

    # 5  yra bent vienas specialus simbolis
    if any(s in specialus for s in slaptazodis):
        balai += 1

    return balai


# Nuskaitome slaptazodzius po viena
with open("slaptazodziai.txt", "r")as f:
    slaptazodziai = f.read().split()

# 3 uzd pagal baalu skaiciu skirsto i skirtingus listus
silpni = []
vidutiniai = []
stiprus = []

for s in slaptazodziai:
    balai = ivertink(s)
    if balai <= 2:
        silpni.append(s)
    elif balai <= 3:
        vidutiniai.append(s)
    else:
        stiprus.append(s)

print("Silpni:", silpni)
print("Vidutiniai:", vidutiniai)
print("Stiprus:", stiprus)