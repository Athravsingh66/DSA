# Question
# Codeforces 1878C -  Vasilije in Cacak 




# Solution
t = int(input())

for _ in range(t):
    n,k,x = map(int,input().split())
    
    min_sum = k*(k+1)//2
    max_sum = (k*(n+(n-k+1)))//2     # Using Arithematic Sum as Total = (no.of element*(First term + Last term))//2
    
    if min_sum <= x <= max_sum:
        print("YES")
    else:
        print("NO")
        