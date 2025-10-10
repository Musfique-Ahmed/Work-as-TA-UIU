a=int(input("Enter A:"))
b=int(input("Enter B:"))
c=int(input("Enter C:"))
if a<=0 and b<=0 and c<=0:
    print ("Invalid input")
else:
    if a+b<=c or a+c<=b or b+c<=a :
        print("Not a triangle")
    