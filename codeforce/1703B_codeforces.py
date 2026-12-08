# Question
# Codeforces 1703B - ICPC Balloons



# Solution
t = int(input())

for _ in range(t):
    n = int(input())
    string = input()
    count = 0
    seen = set()
    
    for alpha in string:
        if alpha in seen:
            count += 1
        else:
            count += 2

        seen.add(alpha)
        
    print(count)
