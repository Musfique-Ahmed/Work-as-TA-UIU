arr = list(map(int, input("Enter jersey numbers: ").split()))
seen, dup = set(), set()
for num in arr:
    if num in seen:
        dup.add(num)
    else:
        seen.add(num)
if dup:
    print("Duplicate jersey numbers:", *dup)
else:
    print("No duplicates")
