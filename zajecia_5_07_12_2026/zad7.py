def dodatnie(liczby):
    tab_dodatnie=[]
    for liczba in liczby:
        if liczba>0:
            tab_dodatnie.append(liczba)
    return(tab_dodatnie)

n=int(input())
tab_wszstkie=[]

for _ in range(n):
    tab_wszstkie.append(int(input()))

print(f"Oryginalne: {tab_wszstkie}")
print(f"Dodatnie: {dodatnie(tab_wszstkie)}")