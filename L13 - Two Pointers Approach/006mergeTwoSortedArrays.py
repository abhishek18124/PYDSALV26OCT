n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

c = [None] * (n + m)

i, j, k = 0, 0, 0

# time : O(n+m)
# space: O(1) excluding input and output space

while i <= n - 1 and j <= m - 1:
    if a[i] <= b[j]:
        c[k] = a[i]
        i += 1
        k += 1
    else:
        # b[j] < a[i]
        c[k] = b[j]
        j += 1
        k += 1

while i <= n - 1:
    c[k] = a[i]
    i += 1
    k += 1

while j <= m - 1:
    c[k] = b[j]
    j += 1
    k += 1

print(c)
