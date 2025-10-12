lenth_Of_Dictionary = int(input("How many items do you want to insert in the dictionary? "))
my_Dictionary = {}

for item in range(lenth_Of_Dictionary):
    key = input("Enter Key: ")
    value = int(input("Enter an Integer: "))
    my_Dictionary[key] = value

def extract_Dictionary_Values_List(dictionary):
    dictionary_Value_List = list(dictionary.values())
    return dictionary_Value_List

dictionary_Value_List = extract_Dictionary_Values_List(my_Dictionary)

def maximum_Value(max_list):
    max_Value = max_list[0]
    for i in max_list:
        if i > max_Value:
            max_Value = i
    return max_Value

max_Value = maximum_Value(dictionary_Value_List)

def minimum_Value(min_list):
    min_Value = min_list[0]
    for i in min_list:
        if i < min_Value:
            min_Value = i
    return min_Value

min_Value = minimum_Value(dictionary_Value_List)

print(f"Maximum Value: {max_Value}")
print(f"Minimum Value: {min_Value}")



#Done
