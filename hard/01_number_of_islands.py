# Count groups of connected land cells in a grid.

def islands(g):
    rows = len(g)
    cols = len(g[0])
    count = 0
    for i in range(rows):
        for j in range(cols):
            if g[i][j] != "1":
                continue
            count += 1
            st = [(i, j)]
            while st:
                r, c = st.pop()
                if r < 0 or c < 0 or r >= rows or c >= cols:
                    continue
                if g[r][c] != "1":
                    continue
                g[r][c] = "0"
                st.append((r + 1, c))
                st.append((r - 1, c))
                st.append((r, c + 1))
                st.append((r, c - 1))
    return count


print(islands([['1','1','0'],['0','0','0'],['0','0','1']]))
