from functools import lru_cache
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        @lru_cache(None)
        def dfs(i):
            if i == len(nums)-1:
                return 1

            res = 1
            for j in range(i+1, len(nums)):
                if nums[j]>nums[i]:
                    res = max(1+dfs(j), res)
            return res

        res = 0
        for i in range(len(nums)):
            res = max(res, dfs(i))
        return res
