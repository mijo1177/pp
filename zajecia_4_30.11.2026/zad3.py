ile_liczb=int(input())
liczby=[]
for _ in range(ile_liczb):
    liczby.append(int(input()))

suma = 0
for liczba in liczby:
    suma+=liczba

srednia=suma/len(liczby)

print(suma)
print(srednia)