class Solution(object):
    def findSubstring(self, s, words):
        if not s or not words:
            return []

        m = len(s)
        k = len(words[0])
        t = len(words)
        d = {}
        r = []

        for w in words:
            d[w] = d.get(w, 0) + 1

        for i in range(k):
            c = {}
            n = 0
            l = i
            for j in range(i, m - k + 1, k):
                w = s[j:j + k]
                if w in d:
                    c[w] = c.get(w, 0) + 1
                    n += 1
                    while c[w] > d[w]:
                        x = s[l:l + k]
                        c[x] -= 1
                        n -= 1
                        l += k
                    if n == t:
                        r.append(l)
                else:
                    c = {}
                    n = 0
                    l = j + k

        return r