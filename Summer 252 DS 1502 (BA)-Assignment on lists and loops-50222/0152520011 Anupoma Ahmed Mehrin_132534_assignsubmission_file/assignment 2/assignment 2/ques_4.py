n = int(input("Enter the number of values: "))

numbers = list(map(float, input(f"Enter {n} numbers separated by space: ").split()))
if len(numbers) != n:
    print("Error: Number of inputs does not match N.")
else:
    avg = sum(numbers) / n
    print("Average:", avg)
