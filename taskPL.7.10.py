n = int(input())

grades = {}

for i in range(n):
    subject, score = input().split()
    grades[subject] = int(score)

max_key = max(grades, key=grades.get)

print(grades)
print(max_key)