string = input("Enter a string: ")
freq= {}

for i in string:
    if i == " ":
        continue
    else:
        freq[i] = freq.get (i,0) + 1
print(freq)