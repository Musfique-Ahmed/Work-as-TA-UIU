age=int(input())
if age >=0 and age<=2:
    print("infant")
elif age >=3 and age <=12:
    print("child")
elif age >=13  and age<=19:
    print('Teenager')
elif age >=20 and age <=25:
    print("young aduld")
elif age >=26 and age <=59:
    print("adult")
elif age>=60 and age <=120:
    print("senior")
elif age <0 and age >120:
    print("invalid")
if age==18 or age==60:
    print('(milestone)')