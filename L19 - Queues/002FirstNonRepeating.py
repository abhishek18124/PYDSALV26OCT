from collections import deque, defaultdict

q = deque()
freq_map = defaultdict(int)

while True:
    ch = input()
    if ch == ".":
        break

    freq_map[ch] += 1
    if freq_map[ch] == 1:
        q.append(ch)

    while q and freq_map[q[0]] > 1:
        q.popleft()

    if q:
        # q is non-empty, whatever is at the front of the queue is the 1st non-repeating character in the stream as of now
        print(q[0])
    else:
        # q is empty i.e. there are no non-repeating characters in the stream as of now
        print(-1)
