# Question
# Codeforces 313A - Ilya and Bank Account




# Solution
n = int(input())

if n >= 0:
    print(n)
else:
    n = abs(n)
    n1 = -(n // 10)
    n2 = -((n // 100) * 10 + (n % 10))
    print(max(n1, n2))
    