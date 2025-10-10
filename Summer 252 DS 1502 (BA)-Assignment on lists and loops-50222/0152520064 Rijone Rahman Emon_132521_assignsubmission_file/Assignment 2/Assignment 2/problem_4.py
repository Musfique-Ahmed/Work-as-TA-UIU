count = int(input("Please enter the count of numbers: "))

numbers = []

total = 0

#Take user input using a for loop
for c in range(1, count+1):
    single_input = float(input(f"Enter your number {c}: "))
    numbers.append(single_input)



#Calculate sum using a for loop
for i in range(len(numbers)):
    total += numbers[i]



average = total/count
print("Average:", average)

#Done