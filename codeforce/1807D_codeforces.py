# Question
# Codeforces 1807D - Odd Queries



# Solution
import sys

input = sys.stdin.readline

t = int(input())

for  _ in range(t):
    n, q = map(int,input().split())
    a = list(map(int,input().split()))
    
    prev = [0] * (n + 1)
    for i in range(n):
        prev[i + 1] = prev[i] + a[i]
    total = prev[n]
        
    for i in range(q):
        l, r, k = map(int,input().split())
        
        old_sum = prev[r] - prev[l-1]
        new_sum = k * (r - l + 1)
        
        new_total = total - old_sum + new_sum
        
        if new_total % 2 != 0:
            print("YES")
        else:
            print("NO")
        