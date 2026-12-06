class Solution(object):
    def isValid(self, s):
        k = []
        m = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if c in m:
                if not k or k[-1] != m[c]:
                    return False
                k.pop()
            else:
                k.append(c)

        return len(k) == 0