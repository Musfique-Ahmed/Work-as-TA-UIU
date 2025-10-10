from math import floor
def group_by_function(lst, func):
    grouped = {}
    for item in lst:
        key = func(item)
        if key in grouped:
            grouped[key].append(item)
        else:
            grouped[key] = [item]
    return grouped

numbers = [7, 23, 3.2, 3.3, 8.4]
grouped_numbers = group_by_function(numbers, floor)
print("Grouped by floor:", grouped_numbers)

words = ['Red', 'Green', 'Black', 'White', 'Pink']
grouped_words = group_by_function(words, len)
print("Grouped by length:", grouped_words)
