# Question
# Codeforces 34B - Sale



# Solution
n,m = map(int,input().split())
prices = list(map(int,input().split()))
prices.sort()
money_earn = 0

for price in prices[:m]:
    if price < 0:
        money_earn += abs(price)

print(money_earn)
