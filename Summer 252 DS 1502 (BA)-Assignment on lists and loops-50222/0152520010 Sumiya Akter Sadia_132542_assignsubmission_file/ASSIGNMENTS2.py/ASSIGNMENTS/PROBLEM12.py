list_=list(map(int,input("Enter the numbers: ").split()))

maximum=list_[0]
for x in list_:
    if x>maximum:
        maximum=x
print(maximum)        