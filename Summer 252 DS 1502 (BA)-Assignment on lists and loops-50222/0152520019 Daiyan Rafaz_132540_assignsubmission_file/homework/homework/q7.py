A=int(input("Enter choice of conversion:"))
B=float(input("Enter the temperature in Celsius/Fahrenheit:"))

if A==1:
    print("The converted temperature is",(9/5*B)+32,"F")
else:
    print("The converted temperature is",(B-32)*5/9,"C")