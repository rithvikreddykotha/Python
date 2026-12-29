# Length of the longest substring without repeating letters.

def longest(s):
    cur = ""
    best = 0
    for c in s:
        if c in cur:
            pos = cur.index(c)
            cur = cur[pos + 1:]
        cur = cur + c
        size = len(cur)
        if size > best:
            best = size
    return best


print(longest('abcabcbb'))
