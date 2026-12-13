# Question
# COdeforces 1896A - Jagged Swaps



# Solution
t = int(input())

for _ in range(t):
    n = int(input())
    element = list(map(int,input().split()))
    
    if element[0] == 1:
        print("YES")
    else:
        print("NO")
        