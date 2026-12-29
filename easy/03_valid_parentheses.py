# Check if brackets are opened and closed in the right order.

def is_valid(s):
    st = []
    p = {')': '(', ']': '[', '}': '{'}
    for c in s:
        if c in p:
            if not st or st.pop() != p[c]:
                return False
        else:
            st.append(c)
    return len(st) == 0


print(is_valid('([]){}'))
