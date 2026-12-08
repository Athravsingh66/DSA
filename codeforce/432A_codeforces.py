# Question
# Codeforces 432A - Choosing Teams




# Solution
n,k = map(int,input().split())
participate = list(map(int,input().split()))
count = 0

for i in range(n):
    time = 5 - participate[i]
    if time >= k:
        count += 1
    
print(count//3)
    