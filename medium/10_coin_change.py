# Fewest coins needed to make an amount.

def coin_change(coins, amt):
    big = amt + 1
    dp = []
    for i in range(amt + 1):
        dp.append(big)
    dp[0] = 0
    for i in range(1, amt + 1):
        for c in coins:
            if c > i:
                continue
            val = dp[i - c] + 1
            if val < dp[i]:
                dp[i] = val
    if dp[amt] == big:
        return -1
    return dp[amt]


print(coin_change([1,2,5], 11))
