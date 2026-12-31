class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        path = []
        def backtrack(path):
            if len(nums) == len(path):
                res.append(path.copy())
                return

            for n in nums:
                if n in path:
                    continue

                path.append(n)
                backtrack(path)

                
                path.pop()

        backtrack([])
        return res