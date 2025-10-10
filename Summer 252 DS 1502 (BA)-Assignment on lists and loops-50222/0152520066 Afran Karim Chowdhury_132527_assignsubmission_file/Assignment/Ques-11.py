num = input()    
i = len(num) - 1
rev = ""
while i >= 0:
    rev += num[i]
    i -= 1

print(rev)
