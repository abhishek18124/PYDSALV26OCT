arr = list(map(int, input().split()))
k = int(input())

freq = [0] * (k + 1)

# time : O(n) to build freq[]
for x in arr:
    freq[x] += 1

# print(freq)

for i in range(k + 1):  # [0, k+1) i.e. [0, k]
    f = freq[i]
    # print 'i' f times
    for _ in range(f):
        print(i, end=" ")

# time : O(n + k)
# space: O(k) due freq[]
