s = 0
for i in range(int(input(""))):
    x = int(input(""))
    n = int(input(""))
    for j in range(x,n):
        if i%j == 0:
            s = s + 0
        else :
            s = s + 1
    print(s)
