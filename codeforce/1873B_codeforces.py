# Question
# Codeforces 1873B - Good Kid




# Solution
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int,input().split()))
    
    low = min(a)
    a.remove(low)
    product = low + 1
    for i in a:
        product *= i
    
    print(product)
    