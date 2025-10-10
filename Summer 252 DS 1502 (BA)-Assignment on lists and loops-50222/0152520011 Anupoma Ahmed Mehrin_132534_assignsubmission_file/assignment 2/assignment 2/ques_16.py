times_input = input("Enter finish times (in seconds) separated by spaces: ").split()

index = 0
while index < len(times_input):
    times_input[index] = float(times_input[index])
    index += 1

sorted_times = times_input[:]

i = 0
while i < len(sorted_times) - 1:
    j = 0
    while j < len(sorted_times) - 1 - i:
        if sorted_times[j] > sorted_times[j + 1]:
            # Swap
            temp = sorted_times[j]
            sorted_times[j] = sorted_times[j + 1]
            sorted_times[j + 1] = temp
        j += 1
    i += 1

first = sorted_times[0]
second = sorted_times[1]
third = sorted_times[2]

i = 0
while i < len(times_input):
    if times_input[i] == first:
        print("1st place: Participant", i + 1)
    elif times_input[i] == second:
        print("2nd place: Participant", i + 1)
    elif times_input[i] == third:
        print("3rd place: Participant", i + 1)
    i += 1
