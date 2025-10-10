number = int(input("Enter a positive integer number to find the sum of the first number terms of the series: "))

odd_positive_even_nagetive_series = []
add = 0

if number >= 0:
    if number == 0:
        odd_positive_even_nagetive_series.append(1)
    else:
        odd_positive_even_nagetive_series.append(1)
        odd_positive_even_nagetive_series.append(-2)
        for i in range(1, number+1):
            if i%2 == 1:
                odd_positive_even_nagetive_series.append(odd_positive_even_nagetive_series[i-1]+2)
            elif i%2 == 0:
                odd_positive_even_nagetive_series.append(-(odd_positive_even_nagetive_series[i]+1))
    for p in range(len(odd_positive_even_nagetive_series)):
        print(odd_positive_even_nagetive_series[p], end=" ")
    for a in range(len(odd_positive_even_nagetive_series)-1):
        add += odd_positive_even_nagetive_series[a]
    print("\n", add)



else:
    print("Sorry! you enter a nagetive number.") 

#Not done yet