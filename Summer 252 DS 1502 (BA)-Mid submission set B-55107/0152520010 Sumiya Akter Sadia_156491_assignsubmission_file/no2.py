x,y=list(map(int,input().split()))
if x==0 and y==0:
    print("Origin")
elif x==0 or y==0:
    print("Axis")
elif x>0 and y>0:
    print("Q1")
elif x<0 and y>0:
    print("Q2")
elif x<0 and y<0:
    print("Q3")
elif x>0 and y<0:
    print("Q4")
else:
    print("Invalid")