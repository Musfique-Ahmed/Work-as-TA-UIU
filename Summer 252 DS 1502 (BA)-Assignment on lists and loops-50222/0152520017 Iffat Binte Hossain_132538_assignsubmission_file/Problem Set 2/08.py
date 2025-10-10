n = int(input("Enter the value: "))
total= 0
for i in range(1,n+1):
    if (n%i==0):
        total = total + 1
if total==2:
    print("Prime")
else:
    print("Not Prime")
  
       

    