times = list(map(int, input("Enter the times: ").split()))


indexed_times = []
for i in range(len(times)):
    indexed_times.append((times[i], i))
indexed_times.sort()
print("First Place:", indexed_times[0][1])
print("Second Place:", indexed_times[1][1])
print("Third Place:", indexed_times[2][1])
