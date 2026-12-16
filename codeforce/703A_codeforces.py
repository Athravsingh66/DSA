# Question
# Codeforces 703A - Mishka and Game



# Solution
t = int(input())

mishka = 0
chris = 0
for _ in range(t):
    m,c = map(int,input().split())
    if m > c:
        mishka += 1
    elif m < c:
        chris += 1
        
if mishka > chris:
    print("Mishka")
elif chris > mishka:
    print("Chris")
else:
    print("Friendship is magic!^^")
    