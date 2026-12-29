# Return the k most common numbers.

def top_k(nums, k):
    d = {}
    for n in nums:
        d[n] = d.get(n, 0) + 1
    arr = sorted(d, key=d.get, reverse=True)
    return arr[:k]


print(top_k([1,1,1,2,2,3], 2))
