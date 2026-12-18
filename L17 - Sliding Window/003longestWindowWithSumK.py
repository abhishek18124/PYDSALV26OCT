n, k = map(int, input().split())
arr = list(map(int, input().split()))

# window starts at index i and ends before index j i.e. [i, j)
i, j = 0, 0

win_sum = 0  # tracks the sum of the current window
max_len_so_far = 0  # tracks the length of the longest window whose sum is equal to k

while j < n:
    # expand the window
    win_sum += arr[j]
    j += 1

    # check for violation of window property
    if win_sum > k:
        # window property has been violated so start shrinking
        while win_sum > k:
            win_sum -= arr[i]
            i += 1

    if win_sum == k:
        # we've found a valid window, track its length
        max_len_so_far = max(max_len_so_far, j - i)

print(max_len_so_far)
