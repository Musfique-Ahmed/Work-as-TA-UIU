lenth_Of_Dictionary = int(input("How many items do you want to insert in the dictionary? "))
my_Dictionary = {}

for item in range(lenth_Of_Dictionary):
    key = input("Enter Key: ")
    value = input("Enter Value: ")
    my_Dictionary[key] = value

def is_Value_None(dict):
    del_Key_List = []
    for keys, values in dict.items():
        if dict[keys] == None or dict[keys] == "":
            del_Key_List.append(keys)
    for a_d_item in del_Key_List:
        del dict[a_d_item]
    return dict

my_Dictionary_Clean = is_Value_None(my_Dictionary)
    

print(my_Dictionary_Clean)

#Done