lenth = int(input("Enter a Lenth: "))
store = []



for i in range(lenth):
    number = int(input())
    store.append(number)
    
count = 0

for l in range(1, len(store)):
    if store[l-1] == store[l]:
        count += 1
    
high_Value = 0
second_High_Value = 0

for j in range(len(store)):
    if high_Value < store[j]:
        high_Value = store[j]
store.remove(high_Value)

for k in range(len(store)):
    if second_High_Value < store[k]:
        second_High_Value = store[k]
        
if count == len(store):
    print("NA")
else:
    print(f"Second largest distinct value:", second_High_Value)