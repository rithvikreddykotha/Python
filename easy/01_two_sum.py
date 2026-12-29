# Find indexes of two numbers that add up to target.

def two_sum(nums, t):
    d = {}
    for i in range(len(nums)):
        x = t - nums[i]
        if x in d:
            return [d[x], i]
        d[nums[i]] = i


print(two_sum([2,7,11,15], 9))
