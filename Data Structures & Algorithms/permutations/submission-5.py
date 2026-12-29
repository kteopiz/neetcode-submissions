class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []

        def bt(used):
            if len(path) == len(nums):
                res.append(path.copy())
                return

            for n in range(len(nums)):
                if n in used:
                    continue
                else:
                    path.append(nums[n])
                    used.add(n)
                    bt(used)

                    path.pop()
                    used.remove(n)

        bt(set())
        return res



