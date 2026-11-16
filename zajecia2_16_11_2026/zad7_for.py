a = int(input("Nieujemna liczba całkowita: "))
b = int(2)

for i in range(a):
    if i == 0:
        print("Python 0")
    else:
        print(f"Python {b**i}")