# Question
# Codeforces 500A - New Year Transportation



# Solution
n, t = map(int,input().split())
a = list(map(int,input().split()))

tp = 1
while tp < t:
    tp += a[tp - 1]
if tp == t:
    print("YES")
else:
    print("NO")
