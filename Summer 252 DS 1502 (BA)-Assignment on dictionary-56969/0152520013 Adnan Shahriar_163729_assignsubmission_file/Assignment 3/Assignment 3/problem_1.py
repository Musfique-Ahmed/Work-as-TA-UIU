lenth_Of_Dictionary = int(input("How many items do you want to insert in the dictionary? "))
my_Dictionary = {}

for item in range(lenth_Of_Dictionary):
    key = input("Enter Key: ")
    value = input("Enter Value: ")
    my_Dictionary[key] = value

for keys, values in my_Dictionary.items():
    print(f"{keys}: {values}")


#Done