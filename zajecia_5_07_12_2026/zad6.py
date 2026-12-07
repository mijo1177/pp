def suma_liczb(liczby):
    suma=0
    for liczba in liczby:
        suma=suma+liczba
    return suma

n = int(input())
liczby=[]

for _ in range(n):
    liczby.append(int(input()))

print(suma_liczb(liczby))