a=int(input())
b=a
for i in range(0,a+1):
    print("#"*i)

i=0
for i in range(0,b+1):
    for j in range(i):
        print("#", end="")
    print()