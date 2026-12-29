# Fewest edits to turn one word into another.

def edit(a, b):
    prev = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        cur = [i]
        for j in range(1, len(b) + 1):
            if a[i-1] == b[j-1]:
                cur.append(prev[j-1])
            else:
                cur.append(1 + min(prev[j-1], prev[j], cur[j-1]))
        prev = cur
    return prev[-1]


print(edit('horse', 'ros'))
