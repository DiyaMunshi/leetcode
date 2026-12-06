class Solution(object):
    def longestValidParentheses(self, s):
        k = [-1]
        m = 0

        for i in range(len(s)):
            if s[i] == "(":
                k.append(i)
            else:
                k.pop()
                if not k:
                    k.append(i)
                else:
                    m = max(m, i - k[-1])

        return m