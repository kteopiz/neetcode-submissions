class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # sort
        nums.sort()

        # prune dupes

        res = []
        path = []

        def bt(i):
            if i == len(nums):
                res.append(path.copy())
                return
            
            # term
            if i >= len(nums):
                return

            path.append(nums[i])
            bt(i + 1)

            path.pop()

            while i < len(nums) - 1 and nums[i] == nums[i+1]:
                i += 1
            bt(i + 1)
        
        bt(0)
        return res