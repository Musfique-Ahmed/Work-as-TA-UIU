my_List = [ ( 'Rabbit' , 7), ( 'Elephant' , 15), ( 'Squirrel' , 3), ( 'Cat' , 9), ( 'Dog' , 12)]

my_Dictionary = {}

for key, value in my_List:
    my_Dictionary[key] = value

sorted_Dictionary = dict(sorted(my_Dictionary.items(), key = lambda x : x[1], reverse = True ))

print(f"Converted Dictionary: {my_Dictionary}")

print(f"Sorted Dictionary (descending): {sorted_Dictionary}")


#Done