jersey_input = input("Enter jersey numbers: ").split()

index = 0
while index < len(jersey_input):
    jersey_input[index] = int(jersey_input[index])
    index += 1
duplicates = []

i = 0
while i < len(jersey_input):
    current = jersey_input[i]
    count = 0

    j = 0
    while j < len(jersey_input):
        if jersey_input[j] == current:
            count += 1
        j += 1

    if count > 1 and current not in duplicates:
        duplicates.append(current)
    
    i += 1

if len(duplicates) == 0:
    print("No duplicates")
else:
    print("Duplicate jersey numbers:", *duplicates)
