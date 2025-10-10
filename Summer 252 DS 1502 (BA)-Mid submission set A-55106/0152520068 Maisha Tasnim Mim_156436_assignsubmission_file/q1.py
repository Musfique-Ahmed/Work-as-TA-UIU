age = int(input("enter a age:"))


    
if 0<= age <= 2:
    print ("Infant")
elif 3<= age <=12:
    print("Child")
elif 13<= age <= 19:
    print("Teenager")
    if age== 18:
        print("Teenager(milestone)")
elif 20<= age <=25:
    print("Young Adult")
elif 26<= age <= 59:
    print("Adult")
elif 60<= age <=120:
    print("Senior")
    if age==60:
        print("Senior(milestone)")