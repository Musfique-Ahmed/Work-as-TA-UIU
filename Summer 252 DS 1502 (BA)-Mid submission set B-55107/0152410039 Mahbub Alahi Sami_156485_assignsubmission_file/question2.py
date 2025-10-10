x=int(input("Enter the value of X:"))
y=int(input("Enter the value of y:"))
if x==0 and y==0:
    print("Origin")
else:
    if x==0 or y==0:
        print("Axis")
    elif x>0 and y>0:
        print("Q1")
    elif x<0 and y>0:
        print("Q2")
    elif x<0 and y<0:
        print("Q1")
    elif x>0 and y<0:
        print("Q1")