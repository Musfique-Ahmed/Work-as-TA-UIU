n = int(input())
arr = list(map(int, input().split()))

max = arr [0]
maxlen = 1 

curl = arr [0]
curllen = 1 

for i in range (1, n):
    if arr[i] == curl:
        curllen += 1
else :
    if curllen > maxlen :
        maxlen = curllen 
        max = curl
    curl = arr[i]
    curllen = 1
if curllen > maxlen:
     maxlen = curllen 
     max = curl
print(max, maxlen)