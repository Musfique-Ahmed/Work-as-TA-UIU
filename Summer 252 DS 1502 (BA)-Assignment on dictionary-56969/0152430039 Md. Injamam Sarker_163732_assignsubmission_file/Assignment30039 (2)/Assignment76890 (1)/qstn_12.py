
from collections import defaultdict
import math

data1 = [
    {"character": "Wednesday Addams", "trait": "Dark humor"},
    {"character": "Enid Sinclair", "trait": "Cheerful"},
    {"character": "Thing", "trait": "Helpful"},
    {"character": "Xavier Thorpe", "trait": "Artistic"}
]
key1 = "character"
print([item[key1] for item in data1 if key1 in item])

data2 = [
    {"character": "Eleven", "power": "Telekinesis"},
    {"character": "Mike Wheeler", "power": "Loyalty"},
    {"character": "Will Byers", "power": "Survival"},
    {"character": "Max Mayfield", "power": "Bravery"}
]
key2 = "power"
print([item[key2] for item in data2 if key2 in item])

lst = [7, 23, 3.2, 3.3, 8.4]
func = math.floor
grouped = defaultdict(list)
for e in lst:
    grouped[func(e)].append(e)
print(dict(grouped))




