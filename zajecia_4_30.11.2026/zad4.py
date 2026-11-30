ile_liczb=int(input())
tablica=[]
tablica_dodatnia=[]

for _ in range(ile_liczb):
    tablica.append(int(input()))

for cyfra in tablica:
    if(cyfra>0):
        tablica_dodatnia.append(cyfra)

print(tablica_dodatnia)
print(len(tablica_dodatnia))