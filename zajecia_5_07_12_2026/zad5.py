def czy_parzysta(liczba):
    return liczba%2==0

a=czy_parzysta(int(input()))

if a==True:
    print("Parzysta")
else:
    print("Nieparzysta")
