# For each index, multiply all other numbers without division.

def product(nums):
    res = [1] * len(nums)
    left = 1
    for i in range(len(nums)):
        res[i] = left
        left *= nums[i]
    right = 1
    for i in range(len(nums) - 1, -1, -1):
        res[i] *= right
        right *= nums[i]
    return res


print(product([1,2,3,4]))
