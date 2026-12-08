class Solution(object):
    def lengthOfLongestSubstring(self, s):
        m = {}
        l = 0
        b = 0

        for r in range(len(s)):
            c = s[r]
            if c in m and m[c] >= l:
                l = m[c] + 1
            m[c] = r
            if r - l + 1 > b:
                b = r - l + 1

        return b