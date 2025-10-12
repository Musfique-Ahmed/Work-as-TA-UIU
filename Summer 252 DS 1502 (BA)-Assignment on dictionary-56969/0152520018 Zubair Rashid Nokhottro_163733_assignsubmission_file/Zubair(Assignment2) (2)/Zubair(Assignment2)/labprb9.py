text = input("Enter a string: ")

char_freq = {}

for char in text:
    if char.isalpha():
        char_lower = char.lower()
        if char_lower in char_freq:
            char_freq[char_lower] += 1
        else:
            char_freq[char_lower] = 1

print(char_freq)

