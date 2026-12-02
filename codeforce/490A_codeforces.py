# Question
# COdeforces 490A - Team Olympiad



# Solution
n = int(input())
skills = list(map(int,input().split()))

prog = []
math = []
pe = []

for i in range(n):
    pos = i + 1
    skill = skills[i]
    
    if skill == 1:
        prog.append(pos)
    elif skill == 2:
        math.append(pos)
    elif skill == 3:
        pe.append(pos)
        
teams = min(len(prog),len(math),len(pe))
print(teams)

for i in range(teams):
        print(prog[i],math[i],pe[i])
        