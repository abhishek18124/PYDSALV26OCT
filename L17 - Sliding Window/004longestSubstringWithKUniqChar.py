from collections import defaultdict

s = input()
n = len(s)

k = int(input())

# window starts at index i and ends just before index j i.e. [i, j)
i, j = 0, 0

win_freq_map = defaultdict(int)
max_len_so_far = 0
uniq_cnt = 0

while j < n:
    # expand the window
    win_freq_map[s[j]] += 1
    if win_freq_map[s[j]] == 1:
        uniq_cnt += 1
    j += 1

    # check for violation of window prop.
    if uniq_cnt > k:
        # start shrinking the window
        while uniq_cnt > k:
            win_freq_map[s[i]] -= 1
            if win_freq_map[s[i]] == 0:
                uniq_cnt -= 1
            i += 1

    if uniq_cnt == k:
        # we've found a valid window, track its length
        max_len_so_far = max(max_len_so_far, j - i)


print(max_len_so_far)

# time : O(n)
# space: 26 ~ O(1) due to map
