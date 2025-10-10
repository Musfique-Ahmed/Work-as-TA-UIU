N = int(input("Enter the number of terms: "))

series = []
for i in range(1, N + 1):
    term = i if i % 2 != 0 else -i
    series.append(term)

series_sum = sum(series)
print("Series:", series)
print("Sum of first", N, "terms:", series_sum)