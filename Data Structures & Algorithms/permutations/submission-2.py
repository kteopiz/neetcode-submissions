class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []

        def bt(i, used):
            if len(path) == len(nums):
                res.append(path.copy())
                return
            
            if i >= len(nums):
                return
            
            # # termination?
            # if i >= len(nums):
            #     return

            for n in range(len(nums)):
                if n in used:
                    continue
                else:
                    path.append(nums[n])
                    used.add(n)
                    bt(i+1, used)

                    path.pop()
                    used.remove(n)

                    # bt(i+1, used)

        bt(0, set())
        return res



