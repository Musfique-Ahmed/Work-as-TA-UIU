jerseys = list(map(int, input().split()))

duplicates = [] 
checked = []

i = 0
while i < len(jerseys):
    num = jerseys[i]
    count = 0
    j = 0
    while j < len(jerseys):
        if jerseys[j] == num:
            count += 1
        j += 1
    if count > 1 and num not in checked:
        duplicates.append(num)
        checked.append(num)
    i += 1

if len(duplicates) == 0:
    print("No duplicates")
else:
    print("Duplicate jersey numbers:", *duplicates)