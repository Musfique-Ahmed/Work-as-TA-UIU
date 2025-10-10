def series_sum(N):
    if N == 0:
        return 1  
    
    total = 0
    for i in range(1, N + 1):
        if i % 2 == 0:
            total -= i
        else:
            total += i
    return total

N = int(input())
print(series_sum(N))
