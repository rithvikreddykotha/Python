# Check if all courses can be finished given prerequisites.

def can_finish(n, pre):
    need = []
    nxt = []
    for i in range(n):
        need.append(0)
        nxt.append([])
    for item in pre:
        a = item[0]
        b = item[1]
        nxt[b].append(a)
        need[a] += 1
    q = []
    for i in range(n):
        if need[i] == 0:
            q.append(i)
    done = 0
    while done < len(q):
        c = q[done]
        done += 1
        for x in nxt[c]:
            need[x] -= 1
            if need[x] == 0:
                q.append(x)
    return done == n


print(can_finish(2, [[1,0]]))
