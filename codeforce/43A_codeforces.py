# Question
# COdeforces 43A - Football



# Solution
n = int(input())

matches = {}

for _ in range(n):
    team = input()
    matches[team] = matches.get(team, 0) + 1
    
print(max(matches, key=matches.get))
