# Question
# Codeforces 1881 - Don't Try to Count



# Solution
t = int(input())

for _ in range(t):
    n,m = map(int,input().split())
    x = input()
    s = input()
        
    for i in range(6):  # In Constraint give n*m = 25 , So m = 5 that's why we take range(5) but for loop end at n-1 so that m+1 = 6
        if s in x:
            print(i)
            break
        
        x += x
        
    else:
        print(-1)
        