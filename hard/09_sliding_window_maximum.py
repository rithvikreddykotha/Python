# Max value in every window of size k.

from collections import deque

def window_max(nums, k):
    q = deque()
    res = []
    for i in range(len(nums)):
        while q and nums[q[-1]] < nums[i]:
            q.pop()
        q.append(i)
        if q[0] <= i - k:
            q.popleft()
        if i >= k - 1:
            res.append(nums[q[0]])
    return res


print(window_max([1,3,-1,-3,5,3,6,7], 3))
