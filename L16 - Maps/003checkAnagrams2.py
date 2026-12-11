s = input()
t = input()

# time : O(n)
# space: 26 + 26 ~ O(1)

# assume len(s) and len(t) is equal to n

freq_s = [0] * 26
for ch in s:
    idx = ord(ch) - ord("a")
    freq_s[idx] += 1

print(freq_s)

freq_t = [0] * 26
for ch in t:
    idx = ord(ch) - ord("a")
    freq_t[idx] += 1

print(freq_t)

if freq_s == freq_t:
    print("anagrams")
else:
    print("not anagrams")
