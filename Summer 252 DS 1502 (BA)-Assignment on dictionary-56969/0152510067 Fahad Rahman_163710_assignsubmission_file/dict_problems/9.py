text = "Next semester theke porte boshbo".lower()
freq = {}

for ch in text:
    if ch.isalpha():
        freq[ch] = freq.get(ch, 0) + 1

print(freq)
