# Question
# Codeforces 1520D - Same Differences



# Solution
t = int(input())

for _ in range(t):
    n = int(input())
    nums = list(map(int,input().split()))
    
    freq = {}
    count  = 0
    
    for i in range(n):
        diff = nums[i] - i
        
        if diff in freq:
            count += freq[diff]
            freq[diff] += 1
        else:
            freq[diff] = 1
    
    print(count)
    