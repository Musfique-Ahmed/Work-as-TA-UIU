s = input().lower()
freq = {}
for char in s:
    if char.isalpha():
        freq[char] = freq.get(char, 0) + 1
print(freq)
