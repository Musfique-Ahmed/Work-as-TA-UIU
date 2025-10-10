n = int(input("Enter the number of values: "))
numbers = list(map(float, input(f"Enter {n} numbers separated by space: ").split()))
average = sum(numbers) / n
print("Average:", average)