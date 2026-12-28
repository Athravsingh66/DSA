# Question
# Codeforces 2167A - Square?




# Solution
t = int(input())

for _ in range(t):
    side = list(map(int,input().split()))
    
    if len(set(side)) == 1:
        print("YES")
    else:
        print("NO")
        