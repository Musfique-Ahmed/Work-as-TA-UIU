a = input().split()
duplicates = []
checked = []

for i in a:
    if i in checked:
        continue
    if a.count(i) > 1:
        duplicates.append(i)
    checked.append(i)

if len(duplicates) == 0:
    print("No duplicates")
else:
    print("Duplicate jersey numbers:", " ".join(duplicates))
