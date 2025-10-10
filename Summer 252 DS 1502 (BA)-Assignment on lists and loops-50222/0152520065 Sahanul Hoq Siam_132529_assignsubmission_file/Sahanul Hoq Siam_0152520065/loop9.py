n = int(input()) #fibbonaci

a, b = 1, 1   
if n <= 0:
    print("Error")
elif n == 1:
    print(a)
else:
    print(a, b, end=" ")
    for i in range(3, n+1):  
        c = a + b
        print(c, end=" ")
        a, b = b, c


