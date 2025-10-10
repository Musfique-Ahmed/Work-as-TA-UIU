finish_times = list(map(float,input().split()))

sorted_times = sorted(finish_times)

first_time = sorted_times[0]
second_time = sorted_times[1]
third_time = sorted_times[2]

first_pos = finish_times.index(first_time)
second_pos = finish_times.index(second_time)
third_pos = finish_times.index(third_time)

print("1st position: participent", first_pos)
print("2n position: participent", second_pos)
print("3rd position: participent", third_pos)