class Solution(object):
    def convert(self, s, numRows):
        if numRows == 1 or numRows >= len(s):
            return s

        rows = [""] * numRows
        idx = 0
        stp = 1

        for ch in s:
            rows[idx] += ch
            if idx == 0:
                stp = 1
            elif idx == numRows - 1:
                stp = -1
            idx += stp

        return "".join(rows)