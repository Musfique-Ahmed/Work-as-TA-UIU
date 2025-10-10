def main():
    print("Enter number of rows (N) and columns (M):")
    N, M = map(int, input().split())

    print(f"Enter the matrix of size {N}x{M}:")
    matrix = []
    for _ in range(N):

        row = list(map(int, input().split()))
        matrix.append(row)

    print("Maximum numbers in each row:")
    for row in matrix:
        print(max(row))
if __name__ == "__main__":
    main()