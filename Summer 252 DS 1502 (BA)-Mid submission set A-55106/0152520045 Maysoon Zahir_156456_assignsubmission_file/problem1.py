a=int(input("Age:"))
if 0<=a<=2:
    print("Infant")
elif 3<=a<=12:
    print("Child")
elif 13<=a<=19:
    print("Teenager",end=" ")
    if a==18:
        print("(milestone)")
elif 20<=a<=25:
    print("Young Adult")
elif 26<=a<=59:
    print("Adult")
elif 60<=a<=120:
    print("Senior",end=" ")
    if a==60:
        print("(milestone)")
else:
    print("Invalid")
    
