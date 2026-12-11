s = {"India", "Japan", "Korea", "Russia", "Singapore"}

print(len(s))
print(s)

if "India" in s:
    print("India is present")
else:
    print("India is not present")

if "USA" in s:
    print("USA is present")
else:
    print("USA is not present")

for key in s:
    print(key)

s.add("Thailand")

print(s)

s.remove("Korea")

print(s)

# s.remove("USA") # KeyError
s.discard("USA")

# t = set()
# print(t)
# print(type(t))

s.add("India")

print(s)

l = ["Cambodia", "Malaysia", "Australia"]

s.update(l)

print(s)
