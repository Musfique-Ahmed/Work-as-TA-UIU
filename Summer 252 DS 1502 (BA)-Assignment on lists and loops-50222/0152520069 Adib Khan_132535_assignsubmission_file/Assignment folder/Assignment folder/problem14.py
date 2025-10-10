jersey_numbers = list(map(int, input("Enter jersey numbers separated by space: ").split()))

duplicates = set()
seen = set()
for num in jersey_numbers:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)

if duplicates:
    print("Duplicate jersey numbers:", duplicates)
else:
    print("No duplicate jersey numbers found.")