from collections import Counter

s = input()
t = input()

print(Counter(s))
print(Counter(t))

print(Counter(s) == Counter(t))

cntr_s = Counter(s)
cntr_t = Counter(t)

print(cntr_s["t"])
print(cntr_s["e"])
