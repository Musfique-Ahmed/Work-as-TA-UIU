function_Name = input("Enter a function name: ").lower()

def floor_Group(my_List):
    my_Dictionary = {}
    for i in my_List:
        key = int(i)
        value = []
        for j in my_List:
            if key <= j < key+1:
                value.append(j)
        my_Dictionary[key] = value
    return my_Dictionary

def lenth_Group(my_List):
    my_Dictionary = {}
    for i in my_List:
        key = len(i)
        value = []
        for j in my_List:
            if key == len(j):
                value.append(j)
        my_Dictionary[key] = value
    return my_Dictionary

if function_Name == "floor":
    my_List = list(map(float, input("Enter a float list: ").split()))
    floor = floor_Group(my_List)
    print(floor)
elif function_Name == "lenth":
    my_List = list(map(str, input("Enter a string list: ").split()))
    lenth = lenth_Group(my_List)
    print(lenth)
else:
    print("Wrong funtion!!")


#Done




    
