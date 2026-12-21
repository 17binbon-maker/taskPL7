my_dict = {'a': 1, 'b': 2, 'c': 3}

new_dict = {}

for key, value in my_dict.items():
    new_dict[value] = key

print(new_dict)