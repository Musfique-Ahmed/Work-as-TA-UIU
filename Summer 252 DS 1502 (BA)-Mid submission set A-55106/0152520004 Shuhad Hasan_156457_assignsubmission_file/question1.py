age = int(input("Enter your current age"))
if 0<=age<=2:
    print("infant")
elif 3<=age<=12:
    print("child")
if 13<=age<=19:
    print("teenager")
elif 20<=age<=25:
    print("Young Adult")
elif 26<=age<=59:
    print("Adult")
elif 60<=age<=120:
    print("senior")
else:
    print("invalid")
if age == 18 or age ==60:
    print("milestone")
