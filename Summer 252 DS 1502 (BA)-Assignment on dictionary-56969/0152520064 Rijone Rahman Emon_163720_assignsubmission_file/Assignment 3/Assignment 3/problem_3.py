lenth_Of_Dictionary = int(input("How many items do you want to insert in the dictionary? "))
my_Dictionary = {}

for item in range(lenth_Of_Dictionary):
    key = input("Enter Key: ")
    value = input("Enter Value: ")
    my_Dictionary[key] = value

key_For_Check = input("Enter a key for check: ")

def check_Key(d, key):
    if key in d:
        print(f"Does '{key}' exist? True")
    else:
        print(f"Does '{key}' exist? False")

check_Key(my_Dictionary, key_For_Check)




#Done