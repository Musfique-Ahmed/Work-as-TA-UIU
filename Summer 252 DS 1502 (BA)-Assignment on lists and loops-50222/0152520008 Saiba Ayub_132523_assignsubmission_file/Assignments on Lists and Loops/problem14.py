#problem 14
jersey_numbers = list(map(int,input("Enter those numbers: ").split()))

duplicates = []

for i in jersey_numbers:
    if jersey_numbers.count(i) > 1 and i not in duplicates:
        duplicates.append(i)
duplicates.sort()

if duplicates:
    print("Duplicate jersey numbers:", duplicates)
else:
    print("No duplicates")


   