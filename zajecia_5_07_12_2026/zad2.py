def ocena(punkty):
    if punkty<50:
        return 2
    if punkty<70:
        return 3
    if punkty<90:
        return 4
    return 5

for i in range(3):
    imie=str(input("Podaj imie: "))
    ile_pkt=int(input("Ile pkt: "))
    print(ocena(ile_pkt))