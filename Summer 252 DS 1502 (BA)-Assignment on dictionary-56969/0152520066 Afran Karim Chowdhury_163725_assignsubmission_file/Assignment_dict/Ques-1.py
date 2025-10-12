my_dict = {}
while True  :
    key = input("Enter the key : ")
    value = input("Enter the value : ")
    if key.lower()  == "stop" and value.lower() == "stop":
       break 
    else:
         
       my_dict[key] = value
for i in my_dict :
   print(f"{i}:{my_dict[i]}")
   
       