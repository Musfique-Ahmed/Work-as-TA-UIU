n = int(input()) 

if n <= 1:
    print("It's not a prime number")
else:
    is_prime = True
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
            break

    if is_prime:
        print("It's a prime number")
    else:
        print("It's not a prime number")
        
