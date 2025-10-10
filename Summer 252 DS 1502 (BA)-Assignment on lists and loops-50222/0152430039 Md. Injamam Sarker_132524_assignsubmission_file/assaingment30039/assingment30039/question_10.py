N = int(input())

total = 0
for i in range(1, N + 1):
    if i % 2 == 1:  
        total += -2 * ((i + 1) // 2)
    else:           
        total += 2 * (i // 2) + 1  
        total -= 2  

print(total)


