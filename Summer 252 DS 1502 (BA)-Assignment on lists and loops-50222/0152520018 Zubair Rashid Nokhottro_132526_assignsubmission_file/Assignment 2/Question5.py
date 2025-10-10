x= int(input("Enter the Value of x:"))
y=int(input("Enter the Value of y:"))
if y > x:
    for i in range(x , y+1):
        print(i**2 , end=' ' )
    print("END")
else:
    print("The value of 'y' is not greater than the value of 'x'" ,"," "y<x")