# Check if a string can be split into dictionary words.

def word_break(s, words):
    size = len(s)
    dp = []
    for i in range(size + 1):
        dp.append(False)
    dp[0] = True
    for i in range(1, size + 1):
        for w in words:
            start = i - len(w)
            if start < 0:
                continue
            if not dp[start]:
                continue
            part = s[start:i]
            if part == w:
                dp[i] = True
                break
    return dp[size]


print(word_break('leetcode', ['leet','code']))
