jerseys = list(map(int, input().split()))

seen = set()
duplicates = set()

for num in jerseys:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)

for dup in duplicates:
    print(dup)
