s = input()

seen = set()

ans = 0

for ch in s:
    if ch in seen:
        ans += 2
        seen.remove(ch)
    else:
        seen.add(ch)

# if len(seen) > 0:
#     ans += 1

if seen:
    ans += 1

print(ans)
