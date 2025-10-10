N = int(input("Enter the length of the Fibonacci series: "))

fib_series = []
a, b = 0, 1
for _ in range(N):
    fib_series.append(a)
    a, b = b, a + b
print("Fibonacci series:", fib_series)