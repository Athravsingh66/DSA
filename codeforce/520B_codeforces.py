# Question
# Codeforces 520B - Two Buttons




# Solution
n, m = map(int, input().split())
count = 0

while m > n:
    if m % 2 == 0:
        m //= 2
    else:
        m += 1

    count += 1

count += n - m

print(count)