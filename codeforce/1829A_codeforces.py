# Question
# Codefores 1829A - Love Story



# Solution
t = int(input())
target = "codeforces"

for  _ in range(t):
    s = input().strip()
    count = 0
    
    for a,b in zip(s,target):
        if a != b:
            count += 1
            
    print(count)
