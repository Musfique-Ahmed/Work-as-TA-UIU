lenth = int(input("Enter lenth of a fibonacci series: "))

fibonacci_series = [0, 1]



if lenth > 0 :


    #Calculate the Fibonacci series using a for loop
    for f in range(1, lenth, 1):
        fibonacci = fibonacci_series[f-1] + fibonacci_series[f]
        fibonacci_series.append(fibonacci)
    

    #Output the Fibonacci series using a for loop
    for i in range(1, len(fibonacci_series), 1):
        print(fibonacci_series[i], end=" ")



else:
    print("You enter a lenth of a series less then 1.")

#Done



