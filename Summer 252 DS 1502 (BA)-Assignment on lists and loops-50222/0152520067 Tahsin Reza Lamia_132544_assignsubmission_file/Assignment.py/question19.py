# Print the square of numbers from 1 to n, each square printed i times on a new line.
n = int(input())
for i in range(1, n + 1):
    square = i * i
print(str(square) * i)