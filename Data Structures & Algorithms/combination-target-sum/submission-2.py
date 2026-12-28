class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []    
        
        def bt(i, cur, total):
            if total == target:
                res.append(cur.copy())
                return
            
            if total > target or i >= len(nums):
                return

            # continue to use this number
            cur.append(nums[i])
            bt(i, cur, total + nums[i])

            # do not re-use this number
            # halt current freq of this number here
            cur.pop()
            bt(i + 1, cur, total)
        
        bt(0, [], 0)
        return res
            
            
        