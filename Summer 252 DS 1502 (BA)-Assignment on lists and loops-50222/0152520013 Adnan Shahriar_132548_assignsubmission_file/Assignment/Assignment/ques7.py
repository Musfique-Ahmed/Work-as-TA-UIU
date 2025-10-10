def fact(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
x =int(input())

outcome = fact(x)

print (outcome)