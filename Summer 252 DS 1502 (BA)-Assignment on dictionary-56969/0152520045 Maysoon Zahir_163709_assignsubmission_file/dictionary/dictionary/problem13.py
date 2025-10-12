import math
numbers = [7, 23, 3.2, 3.3, 8.4]
grouped = {}
for n in numbers:
    k = math.floor(n)
    grouped.setdefault(k, []).append(n)
print(grouped)