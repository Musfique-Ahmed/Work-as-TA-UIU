from math import floor
from collections import defaultdict

def group_by_function(lst, func):
    grouped = defaultdict(list)
    for item in lst:
        grouped[func(item)].append(item)
    return dict(grouped)

print(group_by_function([7, 23, 3.2, 3.3, 8.4], floor))
print(group_by_function(['Red', 'Green', 'Black', 'White', 'Pink'], len))
