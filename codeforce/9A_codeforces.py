# Question
# COdeforces 9A - Die Roll



# Solution
def gcd(a,b):
    while b:
        a, b = b, a % b
    return a

y,w = map(int,input().split())

max_roll= max(y,w)
fav_outcome = 6 - max_roll + 1
total = 6

common = gcd(fav_outcome,total)

print(f"{fav_outcome // common}/{total // common}")
