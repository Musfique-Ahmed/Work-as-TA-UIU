def main():

    print("Enter number of rows (N) and columns (M):")
    N, M = map(int, input().split())

    print(f"Enter the matrix of size {N}x{M}:")
    matrix = []
    for _ in range(N):
        row = list(map(int, input().split()))
        matrix.append(row)

    transpose = []
    for j in range(M):
        new_row = []
        for i in range(N):
            new_row.append(matrix[i][j])
        transpose.append(new_row)

    for row in transpose:
        print(' '.join(map(str, row)))


if __name__ == "__main__":
    main()