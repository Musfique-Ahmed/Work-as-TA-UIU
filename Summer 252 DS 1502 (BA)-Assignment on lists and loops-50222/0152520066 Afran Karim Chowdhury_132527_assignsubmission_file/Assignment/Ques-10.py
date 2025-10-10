N = int(input())

if N == 0:
    print(1)
elif N % 2 == 0:  # even index → positive
    print(N + 1)
else:             # odd index → negative
    print(-(N + 1))
