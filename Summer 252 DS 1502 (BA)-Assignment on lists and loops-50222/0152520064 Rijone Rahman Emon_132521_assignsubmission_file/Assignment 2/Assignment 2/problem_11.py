number = str(int(input("Enter a number to reverse it: ")))


max_index = len(number)-1
min_index = 0

#Reverse a number entered by the user using a while loop
while max_index >= min_index:
    print(number[max_index], end="")
    max_index -= 1

#Done



