func=input()
if func=='floor':
    talika=[7, 23, 3.2, 3.3, 8.4] 
    dict1={}
    for i in talika:
        key=int(i)
        if key not in dict1:
            dict1[key]=[]
        dict1[key].append(i)
    print(dict1)
if func=='len':
    talika=['Red', 'Green', 'Black', 'White', 'Pink'] 
    dict1={}
    for i in talika:
        key=len(i)
        if key not in dict1:
            dict1[key]=[]
        dict1[key].append(i)
    print(dict1)