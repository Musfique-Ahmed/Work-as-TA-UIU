age = int(input("Enter your age: "))
if age>=0 and age <=120:
    if  0<= age <= 2:
        print ("Infant")
    elif 3<= age <= 12:
        print("Child")
    elif 13<= age <= 19:
        print("Teenager", end=" ")
        if age == 18:
           print("(milestone)")     
    elif 20<= age<= 25:
        print ("Young Adult")
    elif 26<= age <= 59:
        print ("Adult")
    elif 60 <= age <= 120:
        print("Senior",end=" ")
        if age == 60:
            print("(milestone)")
else:
    print("Invalid")
    
