# Question
# Codeforces 474B - Worms




# Solution
n = int(input())
a = list(map(int,input().split()))

total = 0
previous = []

for i in a:
    total += i
    previous.append(total)
    
m = int(input())
b = list(map(int,input().split()))

for j in b:
    low, high = 0, n-1
    while low < high:
        mid = (low + high)//2
        if previous[mid] >= j:
                high = mid
        else:
            low = mid + 1
            
    print(low + 1)
    