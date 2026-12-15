# Question
# Codeforces 1850D - Balanced Round



# Solution
t = int(input())

for _ in range(t):
    n, k = map(int,input().split())
    problem = sorted(list(map(int,input().split())))
    
    count = 1
    max_count = 1
    for i in range(1,n):
        if problem[i] - problem[i-1] <= k:
            count += 1
        else:
            count = 1
            
        if count > max_count:
            max_count = count
    
    print(n - max_count)
    