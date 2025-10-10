user=int(input("enter a number:"))
if user<=1:
    print("Not Prime")
else:
    for i in range(2,user):
        if user%i!=0:
            print("Prime")
            break
        else:
            print('Not Prime')
            break