def main():
    print("enter number of rows (N) and colums(M):")
    N , M =  map(int,input().split())
    print(f"enter the matrix of size{N}x{M}:")
    matrix = []
    for _ in range(N):
        row = list(map(int, input().split()))
        matrix.append(row)

    print("maximum number in each row:")
    for row in matrix:
        print(max(row))
if __name__=="__main__":
    main()