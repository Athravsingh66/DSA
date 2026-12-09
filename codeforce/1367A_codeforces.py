# Question
# Codeforces 1367A - Short Substrings




# Solution
def sub_str():
    t = int(input())

    for _ in range(t):
        a = input()
        
        print(a[::2] + a[-1])
    
sub_str()