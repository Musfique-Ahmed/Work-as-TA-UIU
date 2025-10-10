def find_duplicates(jersey_numbers):
    seen = set()
    duplicates = []
    
    for num in jersey_numbers:
        if num in seen and num not in duplicates:
            duplicates.append(num)
        else:
            seen.add(num)
    return duplicates

jersey_numbers = list(map(int, input().split()))

duplicates = find_duplicates(jersey_numbers)

if duplicates:
    print("Duplicate jersey numbers:", *duplicates)
else:
    print("No duplicates")