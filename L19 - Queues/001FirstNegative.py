from collections import deque

# time : O(n)
# space: O(k) due to queue

n, k = map(int, input().split())
arr = list(map(int, input().split()))

i, j = 0, 0

# window starts at the ith index and ends just before the jth index
# i.e. window extends from [i, j)

ans = []  # tracks the 1st negative for each window
q = deque()

while j < k:
    if arr[j] < 0:
        q.append(arr[j])

    j += 1

if q:
    # q is non-empty, current window has negative elements
    ans.append(q[0])
else:
    # q is empty, current window has no negative elements
    ans.append(0)

while j < n:
    # slide the window
    if arr[i] < 0:
        q.popleft()

    i += 1

    if arr[j] < 0:
        q.append(arr[j])

    j += 1

    # update the answer
    if q:
        # q is non-empty, current window has negative elements
        ans.append(q[0])
    else:
        # q is empty, current window has no negative elements
        ans.append(0)


print(ans)
