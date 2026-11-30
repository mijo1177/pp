ile_liczb=int(input("ILE LICZB: "))
tablica=[]
for _ in range(ile_liczb):
    tablica.append(int(input("PODAJ LICZBA: ")))

szukana=int(input("SZUKANA: "))

#for indeks in range(len(tablica)):
#    print(indeks, tablica[indeks])

for indeks in range(len(tablica)):
    if tablica[indeks] is szukana:
        print(indeks)