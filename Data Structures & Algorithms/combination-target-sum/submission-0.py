class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(start, path, remaining):
            if remaining == 0:
                res.append(path.copy())

            for i in range(start, len(nums)):
                if nums[i] > remaining:
                    continue

                path.append(nums[i])
                dfs(i, path, remaining-nums[i])
                path.pop()

        dfs(0, [], target)
        return res
        