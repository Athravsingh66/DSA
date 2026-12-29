# Question
# Codeforces 1926A - Vlad and the Best of Five




# Solution
t = int(input())

for _ in range(t):
    s = input()
    
    if s.count("A") > s.count("B"):
        print("A")
    else:
        print("B")
        