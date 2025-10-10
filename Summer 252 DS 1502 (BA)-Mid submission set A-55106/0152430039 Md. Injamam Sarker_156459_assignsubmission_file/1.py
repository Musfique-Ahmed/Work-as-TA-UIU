age=int(input("Enter your age:"))
if 0<= age <=120 :
    if 0<= age <=3 :
       print("Infant")
    elif 3<= age <=12 :
       print("Child")
    elif 13<= age <=19 :
       print("Teenager")
    elif 20<= age <=25 :
       print("Young Adult")
    elif 26<= age <=59 :
       print("Adult")
    elif 60<= age <=120 :
       print("Senior")
elif age==18 and age== 60:
        print("(milestone)")
else:
    print("Invalid")    
    