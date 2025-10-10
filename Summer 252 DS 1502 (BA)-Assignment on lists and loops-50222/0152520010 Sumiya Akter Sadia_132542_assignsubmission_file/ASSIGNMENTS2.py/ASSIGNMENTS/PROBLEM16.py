times=list(map(int,input("Enter the numbers: ").split()))
winners=[]
for _ in range(3):
    min_time=times[0]
    min_index=0
    for i in range(len(times)):
        if times[i]<min_time:
            min_time=times[i]
            min_index=i
    winners.append(min_index)       
    times[min_index]=float('inf')
print("First Place: ",winners[0])   
print("Second Place: ",winners[1]) 
print("Third Place: ",winners[2])
        
