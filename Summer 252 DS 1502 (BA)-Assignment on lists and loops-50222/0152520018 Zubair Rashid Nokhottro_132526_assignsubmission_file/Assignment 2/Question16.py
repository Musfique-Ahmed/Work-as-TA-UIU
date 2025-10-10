finish_times = list(map(float , input().split()))
sorted_times = sorted(finish_times)

first_time = sorted_times[0]
second_time = sorted_times[1]
third_time = sorted_times[2]

first_pos = finish_times.index(first_time) + 1
second_pos = finish_times.index(second_time) + 1
third_pos = finish_times.index(third_time) + 1  

print("1st Position: Participant" , first_pos)
print("2nd Position: Participant" , second_pos)
print("3rd Position: Participant" , third_pos)



