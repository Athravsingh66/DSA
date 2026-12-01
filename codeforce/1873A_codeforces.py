# Question
# Codeforces 1873A - Short Sort



# Solution
t = int(input())

for _ in range(t):
    letter = input().strip()

    if letter[0] == "a" or letter[1] == "b" or letter[2] == "c":
        print("YES")
    else:
        print("NO")
        
        