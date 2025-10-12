lenth_Of_Dictionary = int(input("How many items do you want to insert in the dictionary? "))
my_Dictionary = {}

for item in range(lenth_Of_Dictionary):
    key = input("Enter Key: ")
    value = list(map(str, input("Enter a List: ").split()))
    my_Dictionary[key] = value

my_List = []

for keys, values in my_Dictionary.items():
    single_list = []
    single_list.append(keys)
    for i in values:
        single_list.append(i)
    my_List.append(single_list)

print(my_List)


#Done
