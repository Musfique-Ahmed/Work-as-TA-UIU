lenth_Of_Dictionary = int(input("How many items do you want to insert in the dictionary? "))
my_Dictionary = {}

for item in range(lenth_Of_Dictionary):
    key = input("Enter Key: ")
    value = int(input("Enter number of solded book: "))
    my_Dictionary[key] = value

def extract_Dictionary_Values_List(dictionary):
    dictionary_Value_List = list(dictionary.values())
    return dictionary_Value_List

dictionary_Value_List = extract_Dictionary_Values_List(my_Dictionary)

def extract_Dictionary_Keys_List(dictionary):
    dictionary_Key_List = list(dictionary.keys())
    return dictionary_Key_List

dictionary_Key_List = extract_Dictionary_Keys_List(my_Dictionary)

def maximum_Value(max_list):
    max_Value = max_list[0]
    for i in max_list:
        if i > max_Value:
            max_Value = i
    return max_Value

max_Value = maximum_Value(dictionary_Value_List)

def maximum_Value_Index(max_value_index_list, max_Value):
    max_Value_Index = ""
    for key, value in max_value_index_list.items():
        if value == max_Value:
            max_Value_Index = key
    return max_Value_Index

max_Value_Index = maximum_Value_Index( my_Dictionary, max_Value )

print(f"The Highest Selling Book genre is {max_Value_Index} and the number of books sold are {max_Value}")




#Done
