age = int(input())
if 0<=age<=2:
    print('Infant')
elif 3<=age<=12:
    print('Child')
elif 13<=age<=19:
    print('Teenager')
elif 20<=age<=25:
    print('Young adult')
elif 26<=age<=59:
    print('Adult')
elif 60<=age<=120:
    print('Senior')
else:
    print('Invalid')
if age == 18 or age == 60:
    print('Milestone')