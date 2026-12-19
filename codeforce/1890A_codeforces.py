# Question
# Codeforces 1890A - Doremy's Paint 3




# Solution
t = int(input())

for _ in range(t):
    n = int(input())
    array = list(map(int,input().split()))
    
    good_array = list(set(array))
    
    if len(good_array) == 1:
        print("YES")
    elif len(good_array) == 2:
        c1 = array.count(good_array[0])
        c2 = array.count(good_array[1])
        
        if abs(c1-c2) <= 1:
            print("YES")
        else:
            print("NO")
    else:
        print("NO")
        