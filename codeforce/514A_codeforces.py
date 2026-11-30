# Question
# Codeforces 514A - Chewbaсca and Number



# Solution
x = input().strip()

result = ""

for i in range(len(x)):
    digit = int(x[i])
    a = 9 - digit
    
    if i == 0 and a == 0:
        result += str(digit)
    elif a < digit:
        result += str(a)
    else:
        result += str(digit)
        
print(result)
