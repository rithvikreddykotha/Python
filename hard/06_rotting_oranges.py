# Minutes until all fresh oranges rot.

def rot(g):
    q = []
    fresh = 0
    for i in range(len(g)):
        for j in range(len(g[0])):
            if g[i][j] == 2:
                q.append((i, j))
            elif g[i][j] == 1:
                fresh += 1
    mins = 0
    while q and fresh:
        new = []
        for i, j in q:
            for a, b in [(i+1,j), (i-1,j), (i,j+1), (i,j-1)]:
                if 0 <= a < len(g) and 0 <= b < len(g[0]) and g[a][b] == 1:
                    g[a][b] = 2
                    fresh -= 1
                    new.append((a, b))
        q = new
        mins += 1
    if fresh:
        return -1
    return mins


print(rot([[2,1,1],[1,1,0],[0,1,1]]))
