# Question
# Codeforces 1374A - Required Remainder




# Solution
t = int(input())

for _ in range(t):
    x,y,n = map(int,input().split())
    
    rem = (n - y) % x
    
    print(n - rem)
    