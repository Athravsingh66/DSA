# Question
# Codeforces 1619A - Square String?




# Solution
t = int(input())

for  _ in range(t):
    s = input().strip()
    mid = len(s) // 2
    
    if s[:mid] == s[mid:]:
        print("YES")
    else:
        print("NO")
        