# Question
# Codeforces - Desorting




# Solution
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    min_diff = None
    already_unsorted = False

    for i in range(n - 1):
        if a[i] > a[i + 1]:
            already_unsorted = True
            break
        diff = a[i + 1] - a[i]
        if min_diff is None or diff < min_diff:
            min_diff = diff

    if already_unsorted:
        print(0)
    else:
        print(min_diff // 2 + 1)
