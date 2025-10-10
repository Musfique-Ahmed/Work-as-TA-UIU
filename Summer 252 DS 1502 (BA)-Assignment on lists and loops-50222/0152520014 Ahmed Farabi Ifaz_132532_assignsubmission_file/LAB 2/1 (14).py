jersey_numbers = input("Enter jersey numbers: ")
jersey_list = list(jersey_numbers)

duplicates = []

for num in jersey_list:
    if jersey_list.count(num) > 1 and num not in duplicates:
        duplicates.append(num)
if duplicates:
    print("Duplicate jersey numbers:", "".join(duplicates))
else:
    print("No duplicates")
