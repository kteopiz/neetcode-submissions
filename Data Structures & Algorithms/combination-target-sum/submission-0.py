class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def backtrack(i, cur, total):
            if total == target:
                res.append(cur.copy())
                return
            # we have exhausted our options
            # or exceeded our total
            if i >= len(nums) or total > target:
                return
            
            
            # can make 2 decisions

            # 1. keep adding this element as an option
            # add it
            cur.append(nums[i])
            backtrack(i, cur, total + nums[i])

            # 2. continue on a tree restraining this amount of the element at i
            # state where it is taken away
            cur.pop()
            backtrack(i + 1, cur, total)
        
        backtrack(0, [], 0)
        return res
            
        