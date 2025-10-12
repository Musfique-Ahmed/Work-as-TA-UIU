tuple_list = [('Rabbit', 7), ('Elephant', 15), ('Squirrel', 3),
              ('Cat', 9), ('Dog', 12)]
converted_dict = dict(tuple_list)
print("Converted Dictionary:")
print(converted_dict)

sorted_dict = dict(sorted(converted_dict.items(), key=lambda item: item[1], reverse=True))
print("Sorted Dictionary (descending):")
print(sorted_dict)
