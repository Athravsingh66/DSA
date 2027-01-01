# Question
# Codeforces 1742B - Increasing




# Solution
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int,input().split()))
    
    if len(set(a)) == n:
        print("YES")
    else:
        print("NO")
        