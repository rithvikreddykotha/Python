# Largest sum of a continuous part of a list.

def max_sub(nums):
    cur = nums[0]
    best = nums[0]
    for i in range(1, len(nums)):
        n = nums[i]
        total = cur + n
        if total > n:
            cur = total
        else:
            cur = n
        if cur > best:
            best = cur
    return best


print(max_sub([-2,1,-3,4,-1,2,1,-5,4]))
