my_dict = {}
pairs = input("Enter the (key:value) pairs in spaces : ")
for i in pairs.split() :
    key,value =  i.split(":")
    if value.isdigit():
      value = int(value)
      my_dict[key]=value
    else:
       my_dict[key]=value
Highest_value = 0
max_key = None
for j in my_dict:
    if my_dict[j]> Highest_value :
        Highest_value=my_dict[j]
        max_key = j
print(f"The Highest Selling Book genre is {max_key} andthe number of books sold are {Highest_value}")
