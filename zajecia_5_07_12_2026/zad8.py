def wczytaj_wynik():
    punkty=int(input())
    while punkty not in range(0,100):
        print("niepoprawny wynik")
        punkty=int(input())
    return(punkty)

n=int(input())
wyniki=[]

for _ in range(n):
    wczytaj_wynik()

print(f"Wyniki {wyniki}")
