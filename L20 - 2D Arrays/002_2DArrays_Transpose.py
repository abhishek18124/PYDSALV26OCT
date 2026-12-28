n = int(input())
arr = [[None] * n for _ in range(n)]

for i in range(n):
    arr[i] = list(map(int, input().split()))

for i in range(n):
    for j in range(i + 1, n):
        arr[i][j], arr[j][i] = arr[j][i], arr[i][j]

# for i in range(n):
#     for j in range(n):
#         print(arr[i][j], end=" ")
#     print()

for i in range(n):
    print(*arr[i])
