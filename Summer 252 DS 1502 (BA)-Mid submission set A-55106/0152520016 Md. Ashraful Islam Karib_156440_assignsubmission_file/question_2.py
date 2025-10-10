n=int(input())
if n==0:
    print('zero')
if n>0:
    if n%2==0:
        print('Postive Even ')
    else:
        print('Positive Odd')
if n<0:
    if n%2==0:
        print('Negative Even ')
    else:
        print('Negative Odd')