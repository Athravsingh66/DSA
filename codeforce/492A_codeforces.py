# Question
# Codeforces 492A - Vanya and Cubes




# Solution
n = int(input())

height = 0
level_cubes = 0
total_used = 0

while True:
    height = height + 1
    level_cubes = level_cubes + height
    total_used = total_used + level_cubes

    if total_used > n:
        height = height - 1
        break

print(height)
