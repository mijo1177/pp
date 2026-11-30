ile_liczb=int(input())
tablica=[]
najwieksza=int(0)

for _ in range(ile_liczb):
    tablica.append(int(input()))

for cyfra in tablica:
    if cyfra>najwieksza:
        najwieksza=cyfra

print(f"NAJ: ", najwieksza)