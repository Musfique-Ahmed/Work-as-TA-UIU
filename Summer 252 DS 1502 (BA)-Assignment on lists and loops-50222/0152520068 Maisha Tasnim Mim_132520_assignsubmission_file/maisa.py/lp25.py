def diagonal_sums(matrix):
    n = len(matrix)
    major_sum = 0
    minor_sum = 0
    for i in range(n):
        major_sum += matrix[i][i]
        minor_sum += matrix[i][n - 1 - i]
    return major_sum, minor_sum

def main():
    print("Enter the size of the matrix:")
    n = int(input())
    matrix = []
    print("Enter the matrix rows:")
    for _ in range(n):
        row_str = input().strip()
        row = [int(c) for c in row_str]
        matrix.append(row)

    major_sum, minor_sum = diagonal_sums(matrix)
    print("Majorsum:", major_sum)
    print("Minorsum:", minor_sum)

    if major_sum > minor_sum:
        print("Majoraligned")
    elif minor_sum > major_sum:
        print("Minoraligned")
    else:
        print("Balanced")

if __name__ == "__main__":
    main()
