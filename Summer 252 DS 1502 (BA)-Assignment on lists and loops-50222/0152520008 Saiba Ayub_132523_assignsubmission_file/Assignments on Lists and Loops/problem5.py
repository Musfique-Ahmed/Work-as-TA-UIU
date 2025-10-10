#problem 5
print("The value of y must be greater than the value of x")
x = int(input("Enter the value of x: "))
y = int(input("Enter the value of y: "))

if y>x:
    for i in range(x,y+1):
        print(i**2,end=" ")
print ("END")