lenth_Of_Dictionary_1 = int(input("How many items do you want to insert in the dictionary 1? "))
my_Dictionary_1 = {}

for item_1 in range(lenth_Of_Dictionary_1):
    key_1 = input("Enter Key of Dictionary 1: ")
    value_1 = input("Enter Value of Dictionary 1: ")
    my_Dictionary_1[key_1] = value_1

lenth_Of_Dictionary_2 = int(input("How many items do you want to insert in the dictionary 2? "))
my_Dictionary_2 = {}

for item_2 in range(lenth_Of_Dictionary_2):
    key_2 = input("Enter Key of Dictionary 2: ")
    value_2 = input("Enter Value of Dictionary 2: ")
    my_Dictionary_2[key_2] = value_2

def merge_Dictionary(dict_1, dict_2):
    merged_Dictionary = {**dict_1, **dict_2}
    return merged_Dictionary

merged_Dictionary = merge_Dictionary(my_Dictionary_1, my_Dictionary_2)

print(f"Merged Dictionary = {merged_Dictionary}")



#Done