class Solution(object):
    def isValidSudoku(self, board):
        r = [set() for _ in range(9)]
        c = [set() for _ in range(9)]
        b = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                v = board[i][j]
                if v == ".":
                    continue
                k = (i // 3) * 3 + (j // 3)
                if v in r[i] or v in c[j] or v in b[k]:
                    return False
                r[i].add(v)
                c[j].add(v)
                b[k].add(v)

        return True