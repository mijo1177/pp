ilosc_studentow=int(input("Podaj ilosc studentow: "))
suma=int(0)
for i in range(0, ilosc_studentow):
    poprawna_wartosc=int(0)
    while poprawna_wartosc==0:
        ilosc_pkt=int(input("Podaj ilosc pkt: "))
        if ilosc_pkt in range(0,101):
            suma=suma+ilosc_pkt
            poprawna_wartosc=1
        else:
            print("niepoprawny wynik")
    i=i+1
print(f"SUMA: {suma}")