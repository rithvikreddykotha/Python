# Merge all overlapping intervals.

def merge(arr):
    arr.sort()
    res = []
    for item in arr:
        start = item[0]
        end = item[1]
        if len(res) == 0:
            res.append([start, end])
            continue
        last = res[-1]
        if start <= last[1]:
            if end > last[1]:
                last[1] = end
        else:
            res.append([start, end])
    return res


print(merge([[1,3],[2,6],[8,10]]))
