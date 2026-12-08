class Solution(object):
    def addBinary(self, a, b):
        i = len(a) - 1
        j = len(b) - 1
        c = 0
        r = []

        while i >= 0 or j >= 0 or c:
            s = c
            if i >= 0:
                s += ord(a[i]) - 48
                i -= 1
            if j >= 0:
                s += ord(b[j]) - 48
                j -= 1
            r.append(str(s & 1))
            c = s >> 1

        return "".join(reversed(r))