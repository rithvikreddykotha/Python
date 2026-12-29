# Binary search in a rotated sorted list.

def search(nums, t):
    l, r = 0, len(nums) - 1
    while l <= r:
        m = (l + r) // 2
        if nums[m] == t:
            return m
        if nums[l] <= nums[m]:
            if nums[l] <= t < nums[m]:
                r = m - 1
            else:
                l = m + 1
        else:
            if nums[m] < t <= nums[r]:
                l = m + 1
            else:
                r = m - 1
    return -1


print(search([4,5,6,7,0,1,2], 0))
