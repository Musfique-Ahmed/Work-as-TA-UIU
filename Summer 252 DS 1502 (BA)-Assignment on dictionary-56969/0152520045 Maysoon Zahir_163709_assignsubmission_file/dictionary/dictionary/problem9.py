text = "Python programming is fun"
freq = {}
for char in text.lower():
    if char != " ":
        freq[char] = freq.get(char, 0) + 1
print(freq)