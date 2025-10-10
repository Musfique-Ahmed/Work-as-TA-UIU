def find_max(lst):
    if lst:
        return max(lst)
    else:
        return "The list is empty."

# Accepting user input
input_str = input("Enter numbers separated by spaces: ")
numbers = list(map(int, input_str.split()))

# Finding and displaying the maximum number
print("The largest number is:", find_max(numbers))

