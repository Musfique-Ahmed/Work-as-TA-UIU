number = int(input("Enter a number to generate the prime power dictionary: "))

prime_List = []

prime_Power_Dictionary = {}

for a in range(2, number+1):
    for aa in range(2, a):
        if a % aa == 0:
            break
    else:
        prime_List.append(a)

for b in prime_List:
    prime_Power_Group_List = []
    for bb in range(1, number+1):
        prime_Power = b**bb
        if prime_Power < 100 and int(prime_Power**0.5)**2 != prime_Power:
            prime_Power_Group_List.append(prime_Power)
    prime_Power_Dictionary[b] = prime_Power_Group_List



print(prime_Power_Dictionary)



#Done

