age=int(input())
if 0<=age<=2:
    print('infant')
elif 3<=age<=12:
    print('child')
elif 13<=age<=19:
    print('Teenager',end="")
elif 20<=age<=25:
    print('Young Adult')
elif 26<=age<=59:
    print('Adult')
elif 60<=age<=120:
    print('Senior',end="")
else:
    print('invalid')
if age==18 or age==60:
    print('(milestone)')
