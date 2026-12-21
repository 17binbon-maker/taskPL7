numbers = list(map(int, input().split()))
count = {}
for x in numbers:
    if x > 0:
        count +=1
print(f"Total positive numbers: {count}")