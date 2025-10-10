user=int(input("enter a number:"))
total=0
for i in range(0,(user+1)):
    if user%2==0:
        total =i+1
    else:
        total =-(i+1)
print("here sum is:",total)
