'''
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
'''

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)
        for i in range(len(nums)-1, -1, -1):
            dp[i] = 1
            for j in range(i+1, len(nums)):
                if nums[j] > nums[i]:
                    dp[i] = max(1+dp[j], dp[i])
        
        return max(dp)