lenth_Of_Dictionary = int(input("How many items do you want to insert in the dictionary? ")) 
my_Dictionary = {}

for item in range(lenth_Of_Dictionary):
    key = input("Enter Key: ")
    value = input("Enter Value: ")
    my_Dictionary[key] = value

key_Sorted_Dictionary = dict(sorted(my_Dictionary.items()))
value_Sorted_Dictionary = dict(sorted(my_Dictionary.items(), key = lambda x : x[1]))

print(f"Sorted by Key: {key_Sorted_Dictionary}")
print(f"Sorted by Value: {value_Sorted_Dictionary}")



#Done