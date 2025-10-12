words = input().lower()


freq = {}

for word in words:
    if word!=" ":
        if word in freq:
            word=word      
            freq[word] += 1
        else:                   
            freq[word] = 1

print(freq)
