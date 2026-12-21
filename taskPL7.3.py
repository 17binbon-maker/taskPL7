s = input("Enter a string: ")

counts = {}

for char in s:
    if char in counts:
        counts[char] += 1
    else:
        counts[char] = 1

n = max(counts, key=counts.get)

print(n)