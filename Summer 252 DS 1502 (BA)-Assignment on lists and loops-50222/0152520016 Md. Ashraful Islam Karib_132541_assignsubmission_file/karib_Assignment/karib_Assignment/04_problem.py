total_number=int(input("how many numbers:"))
n=list(map(float,input("enter numbers:").split()))
average=0
for i in n:
    average +=i/total_number
print ("here average is",average) 