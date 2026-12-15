# Question
# Codeforces 1722A - Spell Check



# Solution
t = int(input())
corr_spell = sorted("Timur")

for _ in range(t):
    n = int(input())
    s = input()
    
    if n == 5 and sorted(s) == corr_spell:
        print("YES")
    else:
        print("NO")
        