n=int(input("podaj ilosc liczb: "))
poprawne=0

for liczba in range(1,n+1):
    print(f"Podaj kwadrat liczby {liczba}")
    proby=0
    odgadnieto=False

    while proby < 3 and not odgadnieto:
        odpowiedz=int(input())
        if odpowiedz==liczba*liczba:
            print("Poprawna odpowiedz")
            poprawne=poprawne+1
            odgadnieto=True
        else:
            print("Bledna odpowiedz")
            proby=proby+1

print(f"Poprawnie rozwiazane: {poprawne}")