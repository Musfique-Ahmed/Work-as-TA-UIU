jerseys = list(map(int, input("Enter jersey numbers:").split()))

duplicates = []   

for num in jerseys:
    if jerseys.count(num) > 1 and num not in duplicates:
        duplicates.append(num)

if duplicates:
    print("Duplicate jersey numbers:", * duplicates)
else:
    print("No duplicates")
