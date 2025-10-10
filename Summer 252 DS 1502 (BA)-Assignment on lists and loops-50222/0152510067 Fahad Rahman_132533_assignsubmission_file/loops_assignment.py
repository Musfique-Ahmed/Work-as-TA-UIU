# Assignment 2

# Problem 1
n = int(input("Enter a number: "))
for i in range(1, n+1):
    print(i, end=" ")
print()

# Problem 2
n = int(input("Enter a number: "))
for i in range(n, 0, -1):
    print(i, end=" ")
print()

# Problem 3
n = int(input("Enter length of binary pattern: "))
for i in range(1, n+1):
    if i % 2 == 0:
        print(0, end="")
    else:
        print(1, end="")
print()

# Problem 4
n = int(input("Enter number of elements: "))
nums = list(map(float, input("Enter the numbers: ").split()))
print("Average:", sum(nums)/n)

# Problem 5
x, y = map(int, input("Enter x and y: ").split())
for i in range(x, y+1):
    print(i*i, end=" ")
print("END")

# Problem 6
import math
a, b = map(int, input("Enter two numbers: ").split())
g = math.gcd(a, b)
l = abs(a*b)//g
print("GCD:", g)
print("LCM:", l)

# Problem 7
n = int(input("Enter number: "))
fact = 1
for i in range(1, n+1):
    fact *= i
print(fact)

# Problem 8
n = int(input("Enter number: "))
if n <= 1:
    print("Not Prime")
else:
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")

# Problem 9
n = int(input("Enter N for Fibonacci: "))
a, b = 1, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a+b
print()

# Problem 10
n = int(input("Enter N: "))
total = 0
for i in range(1, n+1):
    if i % 2 == 0:
        total -= i
    else:
        total += i
print(total)

# Problem 11
n = int(input("Enter number to reverse: "))
rev = 0
while n > 0:
    rev = rev*10 + n%10
    n //= 10
print(rev)

# Problem 12
nums = list(map(int, input("Enter list: ").split()))
print(max(nums))

# Problem 13
nums = list(map(int, input("Enter list: ").split()))
if len(nums) <= 1:
    print("Cannot do this")
else:
    even_sum = sum(nums[i] for i in range(0, len(nums), 2))
    odd_sum = sum(nums[i] for i in range(1, len(nums), 2))
    print("Even index sum:", even_sum)
    print("Odd index sum:", odd_sum)

# Problem 14
nums = list(map(int, input("Enter jersey numbers: ").split()))
duplicates = set([x for x in nums if nums.count(x) > 1])
if duplicates:
    print("Duplicate jersey numbers:", *duplicates)
else:
    print("No duplicates")

# Problem 15
hours = list(map(int, input("Hours Worked: ").split()))
wages = list(map(int, input("Hourly Wage: ").split()))
for i in range(len(hours)):
    if hours[i] <= 40:
        total = hours[i]*wages[i]
    else:
        total = 40*wages[i] + (hours[i]-40)*1.5*wages[i]
    print(f"Employee {i+1}: {int(total)} BDT")

# Problem 16
nums = list(map(int, input("Enter finish times: ").split()))
indexes = sorted(range(len(nums)), key=lambda x: nums[x])
print("First Place:", indexes[0])
print("Second Place:", indexes[1])
print("Third Place:", indexes[2])

# Problem 17
n = int(input("Enter height: "))
for i in range(1, n+1):
    print("*"*i)

# Problem 18
n = int(input("Enter height: "))
for i in range(n, 0, -1):
    print("*"*i)

# Problem 19
n = int(input("Enter height: "))
for i in range(1, n+1):
    print(((str(i*i)+" ")*i).strip())

# Problem 20
n = int(input("Enter N: "))
for i in range(1, n+1):
    for j in range(i, 0, -1):
        print(j, end="")
    for j in range(2, i+1):
        print(j, end="")
    print()
for i in range(n-1, 0, -1):
    for j in range(i, 0, -1):
        print(j, end="")
    for j in range(2, i+1):
        print(j, end="")
    print()

# Problem 21
n = int(input("Enter size of identity matrix: "))
for i in range(n):
    for j in range(n):
        if i == j:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()

# Problem 22
print("Enter Matrix A (3x2):")
A = [list(map(int, input().split())) for _ in range(3)]
print("Enter Matrix B (2x3):")
B = [list(map(int, input().split())) for _ in range(2)]
res = [[0]*3 for _ in range(3)]
for i in range(3):
    for j in range(3):
        for k in range(2):
            res[i][j] += A[i][k]*B[k][j]
for row in res:
    print(*row)

# Problem 23
n, m = map(int, input("Enter rows and columns: ").split())
mat = [list(map(int, input().split())) for _ in range(n)]
for row in mat:
    print(max(row))

# Problem 24
n, m = map(int, input("Enter rows and columns: ").split())
mat = [list(map(int, input().split())) for _ in range(n)]
for j in range(m):
    for i in range(n):
        print(mat[i][j], end=" ")
    print()

# Problem 25
n = int(input("Enter size of square matrix: "))
mat = [list(map(int, input().split())) for _ in range(n)]
major = sum(mat[i][i] for i in range(n))
minor = sum(mat[i][n-i-1] for i in range(n))
print("Major sum:", major)
print("Minor sum:", minor)
if major > minor:
    print("Major aligned")
elif minor > major:
    print("Minor aligned")
else:
    print("Balanced")
