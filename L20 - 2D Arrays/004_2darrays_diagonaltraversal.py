def print_diagonal(arr: list[list[int]], m: int, n: int, i: int, j: int) -> None:
    # print the diagonal that starts at the i,jth cell
    while i <= m - 1 and j <= n - 1:
        print(arr[i][j], end=" ")
        i += 1
        j += 1
    print()


def traverse_diagonally(arr: list[list[int]], m: int, n: int) -> None:
    for i in range(m):
        print_diagonal(arr, m, n, i, 0)

    for j in range(1, n):
        print_diagonal(arr, m, n, 0, j)


m, n = map(int, input().split())
arr = [[None] * n for _ in range(m)]

for i in range(m):
    arr[i] = list(map(int, input().split()))

traverse_diagonally(arr, m, n)
