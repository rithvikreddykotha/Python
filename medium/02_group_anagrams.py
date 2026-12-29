# Group words that use the same letters.

def group(words):
    d = {}
    for w in words:
        letters = sorted(w)
        k = ""
        for ch in letters:
            k = k + ch
        if k in d:
            d[k].append(w)
        else:
            d[k] = [w]
    res = []
    for k in d:
        res.append(d[k])
    return res


print(group(['eat','tea','bat']))
