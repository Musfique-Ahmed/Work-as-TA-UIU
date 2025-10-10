x,y=map(int,input("Enter the spaced values : ").split())
if (x==0 or y==0):
    print("Axis")
    if(x==0 and y==0):
        print("Origin")
if(x>0 and y>0):
        print("Q1")
elif(x<0 and y>0):
        print("Q2")
elif(x<0,y<0):
        print("Q3")
elif(x>0,y<0):
        print("Q3")
        
