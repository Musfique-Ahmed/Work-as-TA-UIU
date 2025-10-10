user_input=list(map(int,(input("here are numbers:").split())))
sum_of_even=0
sum_of_odd=0
for i in user_input:
    if i%2==0:
        sum_of_even +=i
    else:
        sum_of_odd +=i
print ("sum of even",sum_of_even)
print ("sum of odd",sum_of_odd)