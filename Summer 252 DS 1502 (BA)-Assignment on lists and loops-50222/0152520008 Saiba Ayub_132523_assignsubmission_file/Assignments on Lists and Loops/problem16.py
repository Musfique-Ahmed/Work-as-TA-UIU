#problem 16
time = list(map(int,input("Enter the finish times in second: ").split()))
 
for i in time:
    if time.count(i)>1:
        print("Error:T wo or more participants cannot finish at the same time.")
        break
    
first = min(time)
first_index = time.index(first)

second = max(time)
second_index = -1

for i in range(len(time)):
    if time[i]>first and time[i]<second:
        second = time[i]
        second_index = i

third = max(time)
third_index = -1

for i in range(len(time)):
    if time[i]>second and time[i]<third:
        third = time[i]
        third_index = i

print("1st place: ", first_index)
print("2nd place: ", second_index)
print("3rd place: ", third_index)





        
