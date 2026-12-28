class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []

        def backtrack(i):
            # no for loop, need termination condition
            if i >= len(nums):
                res.append(path.copy())
                return

            # add this elem
            path.append(nums[i])
            backtrack(i + 1)

            # do not add this elem
            path.pop()
            backtrack(i + 1)

        backtrack(0)
        return res



