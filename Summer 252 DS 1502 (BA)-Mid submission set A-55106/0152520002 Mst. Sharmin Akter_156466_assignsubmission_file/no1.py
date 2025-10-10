age=int(input())
if age>=0 and age<=120:
    if 0<=age<=2:
        print("infant")
    
    elif 3<=age<=12:
        print("child")
    elif 13<=age<=19:
        print("teenager",end=" ")
        if age==18:
            print("milestone")
    elif 20<=age<=25:
        print("young adult")
    elif 26<=age<=59:
        print("adult")
    elif 60<=age<=120:
        print("senior",end=" ")
        if age==60:
            print("milestone")
else:
    print("invalid")