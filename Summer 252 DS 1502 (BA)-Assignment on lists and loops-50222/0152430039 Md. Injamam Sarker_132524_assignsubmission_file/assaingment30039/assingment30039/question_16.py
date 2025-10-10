times = list(map(float, input().split()))


participants = list(enumerate(times))


participants.sort(key=lambda x: x[1])

print("First position:", participants[0][0])
print("Second position:", participants[1][0])
print("Third position:", participants[2][0])
