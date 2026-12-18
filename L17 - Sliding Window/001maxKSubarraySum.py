n, k = map(int, input().split())
arr = list(map(int, input().split()))

win_sum = 0  # tracks the sum of the current window

# window starts at index i and ends just before index j i.e. [i, j)
i, j = (
    0,
    0,
)  # i : points to the start of the window, j : points to the end of the window

while j < k:
    win_sum += arr[j]
    j += 1

max_win_sum_so_far = win_sum  # tracks the maximum sum of k-sized window

while j < n:
    # slide the window
    win_sum -= arr[i]
    i += 1
    win_sum += arr[j]
    j += 1

    # update the answer
    max_win_sum_so_far = max(max_win_sum_so_far, win_sum)

print(max_win_sum_so_far)

# time : O(n)
# space: O(1)
