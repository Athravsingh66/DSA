# Question
# Codeforces 1367B - Even Array



# Solution
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int,input().split()))
    
    postive = 0
    negative = 0
    
    for i in range(n):
        if i % 2 == 0 and a[i] % 2 != 0:
            postive += 1
        elif i % 2 != 0 and a[i] % 2 == 0:
            negative += 1
            
    if postive == negative:
        print(postive)
    else:
        print(-1)
        