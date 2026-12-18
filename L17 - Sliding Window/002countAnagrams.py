from collections import Counter

s = input()
t = input()

n = len(s)
k = len(t)

t_freq_map = Counter(t)
cnt = 0  # to track no. of anagrams of t in s

# window starts from index i and ends before index j i.e. [i, j)
i, j = 0, 0
win_freq_map = Counter()

while j < k:
    win_freq_map[s[j]] += 1
    j += 1

if t_freq_map == win_freq_map:
    cnt += 1

while j < n:
    # slide the window
    win_freq_map[s[i]] -= 1
    i += 1
    win_freq_map[s[j]] += 1
    j += 1

    # update the answer
    if t_freq_map == win_freq_map:
        cnt += 1

print(cnt)
