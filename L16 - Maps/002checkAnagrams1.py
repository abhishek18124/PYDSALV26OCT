s = input()
t = input()


# time : O(nlogn)
# space : O(n) due to sorted

print(sorted(s))
print(sorted(t))

print(sorted(s) == sorted(t))

# print("".join(sorted(s)))
# print("".join(sorted(t)))
