capital_map = {
    "India": "New Delhi",
    "France": "Paris",
    "Russia": "Moscow",
    "Germany": "Berlin",
}

# print(len(capital_map))

# print(capital_map["India"])
# print(capital_map["USA"]) # KeyError

# if "USA" in capital_map:
#     print(capital_map["USA"])
# else:
#     print("USA is not present in capital_map")


# if "India" in capital_map:
#     print(capital_map["India"])
# else:
#     print("India is not present in capital_map")


# for key in capital_map:
#     print(key)

# print(capital_map.items())

# for key, value in capital_map.items():
#     print(key, value)

capital_map["USA"] = "Washington"

for key in capital_map:
    print(key)


for key, value in capital_map.items():
    print(key, value)

capital_map["Russia"] = "St. Petersberg"


for key, value in capital_map.items():
    print(key, value)


# del capital_map["Italy"] # KeyError

for key, value in capital_map.items():
    print(key, value)
