# Question
# Codeforces 80A - Panoramix's Prediction



# Solution
def prime(num):
    if num < 2:
        return False
    
    i = 2
    while i*i <= num:
        if num % i == 0:
            return False
        i += 1
    return True
    
n, m = map(int,input().split())

next_prime = n + 1
while not prime(next_prime):
    next_prime += 1

if next_prime == m:
    print("YES")
else:
    print("NO")
    