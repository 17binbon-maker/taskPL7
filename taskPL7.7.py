dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}

result = dict1.copy()

for key, value in dict2.items():
    result[key] = value

print(result)