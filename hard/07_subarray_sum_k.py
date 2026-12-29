# Count continuous parts of a list that sum to k.

def count_sub(nums, k):
    d = {}
    d[0] = 1
    s = 0
    res = 0
    for n in nums:
        s = s + n
        need = s - k
        if need in d:
            res = res + d[need]
        if s in d:
            d[s] += 1
        else:
            d[s] = 1
    return res


print(count_sub([1,1,1], 2))
