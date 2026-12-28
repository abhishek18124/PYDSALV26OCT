m, n = map(int, input().split())
arr = [[None] * n for _ in range(m)]

for i in range(m):
    arr[i] = list(map(int, input().split()))

# time : O(mn)

for j in range(n):
    # print the jth column
    if j % 2 == 0:
        # jth column is even, so print it top to bottom
        for i in range(m):  # [0, m) i.e. [0, m-1]
            print(arr[i][j], end=" ")
    else:
        # jth column is odd, so print it bottom to top
        for i in range(m - 1, -1, -1):  # [m-1, -1) i.e. [m-1, 0]
            print(arr[i][j], end=" ")
