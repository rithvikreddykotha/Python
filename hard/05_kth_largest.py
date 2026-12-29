# Find the kth largest number using a heap.

import heapq

def kth(nums, k):
    h = []
    count = 0
    for n in nums:
        if count < k:
            heapq.heappush(h, n)
            count += 1
        else:
            small = h[0]
            if n > small:
                heapq.heappop(h)
                heapq.heappush(h, n)
    ans = h[0]
    return ans


print(kth([3,2,1,5,6,4], 2))
