from collections import defaultdict

arr = list(map(int, input().split()))

# freq_map = dict()  # {}
# # print(type(freq_map))
# # print(len(freq_map))

# for x in arr:
#     # if x in freq_map:
#     #     freq_map[x] += 1
#     # else:
#     #     freq_map[x] = 1

#     freq_map[x] = 1 + freq_map.get(x, 0)

# print(freq_map)

# freq_map = defaultdict(int)
# flag = False  # assume no duplicates
# for x in arr:
#     freq_map[x] += 1
#     if freq_map[x] > 1:
#         flag = True
#         break

# if flag:
#     print("duplicates found")
# else:
#     print("no duplicates")

# print(freq_map)

freq_map = defaultdict(int)
for x in arr:
    freq_map[x] += 1
    if freq_map[x] > 1:
        print("duplicates found")
        break
else:
    print("no duplicates found")
