data = [('Rabbit', 7), ('Elephant', 15), ('Squirrel', 3), ('Cat', 9), ('Dog', 12)]

d = dict(data)

sorted_d = dict(sorted(d.items(), key=lambda x: x[1],reverse=True))
print("Converted Dictionary:")
for key, value in d.items():
    
    print(f"{key} : {value}")

print("Sorted Dictionary(descending):")
for key, value in sorted_d.items():
    
    print(f"{key}: {value}")
