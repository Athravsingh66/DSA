# Question
# Codeforces 1883B - Chemistry




# Solution
t = int(input())

for _ in range(t):
    n, k = map(int,input().split())
    s = input()
    
    freq = [0] * 26
    
    for i in s:
        freq[ord(i) - ord("a")] += 1

    odd_count = 0
    for j in freq:
        if j % 2 == 1:
            odd_count += 1
            
    if odd_count <= k + 1:
        print("YES")
    else:
        print("NO")
        
        
# Another Way to Solve This Problem Complexity is Greater than above One

t = int(input())

for _ in range(t):
    n, k = map(int,input().split())
    s = input()
    
    odd = 0
    for i in set(s):
        if s.count(i) % 2 == 1:
            odd += 1
        
    if odd <= k + 1:
        print("YES")
    else:
        print("NO")
        