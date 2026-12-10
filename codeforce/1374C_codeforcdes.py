# Question
# Codeforces 1374C - Move Brackets



# Solution
t = int(input())

for _ in range(t):
    n = int(input())
    s = input()
    balance = 0
    count = 0
    
    for ch in s:
        if ch == "(":
            balance += 1
        else:
            balance -= 1
            
        if balance < 0:
            count += 1
            balance = 0
            
    print(count)
           