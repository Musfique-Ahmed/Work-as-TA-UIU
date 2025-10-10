N = int(input())
digits = list (map(float ,input().split()))
avg = sum(digits) / N
print ("Average:" , avg)