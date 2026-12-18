# Question
# Codeforces 431A - Black Square




# Solution
calories = list(map(int, input().split()))
s = input().strip()

waste_calories = 0
for i in range(len(s)):
    waste_calories += calories[int(s[i])-1]
    
print(waste_calories)
