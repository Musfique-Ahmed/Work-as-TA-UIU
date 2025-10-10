x=int(input())
y=int(input())

if x==0 and y==0:
    print('origin')
elif x==0 or y==0:
    print('axis')
else:
    if x>0 and y>0:
        print('q1')
    elif x<0 and y>0:
        print('q2')
    elif x<0 and y<0:
        print("q3")
    else:
        print("q4")
                           