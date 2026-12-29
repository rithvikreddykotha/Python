# Find how much rain water the bars can trap.

def trap(h):
    l, r = 0, len(h) - 1
    lm = rm = 0
    res = 0
    while l < r:
        if h[l] < h[r]:
            lm = max(lm, h[l])
            res += lm - h[l]
            l += 1
        else:
            rm = max(rm, h[r])
            res += rm - h[r]
            r -= 1
    return res


print(trap([0,1,0,2,1,0,1,3,2,1,2,1]))
