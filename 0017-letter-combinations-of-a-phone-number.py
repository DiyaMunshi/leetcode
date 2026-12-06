class Solution(object):
    def letterCombinations(self, digits):
        if not digits:
            return []

        m = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        r = []

        def b(i, c):
            if i == len(digits):
                r.append(c)
                return
            for x in m[digits[i]]:
                b(i + 1, c + x)

        b(0, "")
        return r
        