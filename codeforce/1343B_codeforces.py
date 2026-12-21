# Question
# Codeforces 1343B - Balanced Array



# Solution
t = int(input())

for _ in range(t):
    n = int(input())
    if n % 4 != 0:
        print("NO")
    else:
        print("YES")
        even = []
        odd = []   
        
        for i in range(1,n+1):
            if i % 2 == 0:
                even.append(i)
                
        total = sum(even)
        
        for j in range(1,n-1):
            if j % 2 != 0:
                odd.append(j)
                
        odd.append(total - sum(odd))
    
        print(*even, *odd)
