class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        def bt(i, cur, total):
            if target == total:
                res.append(cur.copy())
                return
            
            if total > target or i == len(candidates):
                return 
            
            # include
            cur.append(candidates[i])
            bt(i + 1, cur, total + candidates[i])

            # skip it, must skip ALL instances
            cur.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            bt(i + 1, cur, total)
            
        bt(0, [], 0)
        return res