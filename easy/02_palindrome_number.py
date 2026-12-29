# Check if a number reads the same backwards.

def is_pal(n):
    s = str(n)
    return s == s[::-1]


print(is_pal(121))
