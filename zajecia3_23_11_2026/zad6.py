ile_wartosci=int(0)
suma=int(0)
liczba=int(1)

while liczba!=0:
    liczba=int(input("PODAJ LICZBE: "))
    suma=suma+liczba
    ile_wartosci=ile_wartosci+1

print(f"SUMA: {suma}")
print(f"Liczba wartosci: {ile_wartosci-1}")