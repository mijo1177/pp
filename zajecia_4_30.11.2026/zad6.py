ile_studentow=int(input("ILOSC STUDENTOW: "))
poprawny_wynik=int(0)
tablica=[]

for _ in range(ile_studentow):
    poprawny_wynik=0
    while poprawny_wynik==0:
        wynik=int(input("PODAJ WYNIK: "))
        if wynik<0 or wynik>100:
            print("Podaj prawidlowa wartosc")
        else:
            poprawny_wynik=1
            tablica.append(wynik)

suma=0
liczba_zaliczen=0

for cyfra in tablica:
    suma=suma+cyfra

srednia=suma/len(tablica)

for cyfra in tablica:
    if(cyfra>=50):
        liczba_zaliczen+=1

print(tablica)
print(srednia)
print(liczba_zaliczen)

