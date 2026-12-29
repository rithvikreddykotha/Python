# Find max profit from one buy and one sell.

def max_profit(arr):
    low = arr[0]
    best = 0
    for p in arr:
        low = min(low, p)
        best = max(best, p - low)
    return best


print(max_profit([7,1,5,3,6,4]))
