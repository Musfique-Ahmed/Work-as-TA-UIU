n=int(input('Enter a number n:'))
prime_dict={}

for num in range(2,n+1):
    for i in range(2,num):
        if num%i==0:
            break
        else:
            values=[]
            for gun in range(2,50):
                value=num**gun
                if value<100 and gun!=2:
                    values.append(value)
#cant solve this code
