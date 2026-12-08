class Solution(object):
    def combinationSum(self, candidates, target):
        r = []

        def b(i, t, p):
            if t == 0:
                r.append(list(p))
                return
            if i == len(candidates) or t < 0:
                return
            p.append(candidates[i])
            b(i, t - candidates[i], p)
            p.pop()
            b(i + 1, t, p)

        b(0, target, [])
        return r