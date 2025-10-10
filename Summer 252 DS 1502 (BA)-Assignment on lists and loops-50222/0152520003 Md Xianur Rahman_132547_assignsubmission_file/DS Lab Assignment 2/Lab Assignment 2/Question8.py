N = int(input())
if N <= 1:
    print("Not Prime")
else:
    Is_prime = True
    for i in range(2, int(N**0.5) + 1):
        if N % i == 0:
            Is_prime = False
            break
    if Is_prime:
        print("Prime")
    else:
        print("Not Prime")