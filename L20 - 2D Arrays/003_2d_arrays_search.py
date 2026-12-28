# time : O(m+n)
def sorted_matrix_search(arr: list[list[int]], m: int, n: int, t: int) -> bool:
    i, j = 0, n - 1
    while i <= m - 1 and j >= 0:
        if arr[i][j] == t:
            return True
        elif t > arr[i][j]:
            i += 1
        else:
            # t < arr[i][j]
            j -= 1

    return False  # target not found


m, n = map(int, input().split())
arr = [[None] * n for _ in range(m)]

for i in range(m):
    arr[i] = list(map(int, input().split()))

t = int(input())

print(sorted_matrix_search(arr, m, n, t))
