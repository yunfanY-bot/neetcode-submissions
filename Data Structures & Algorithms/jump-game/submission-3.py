from functools import lru_cache
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        @lru_cache(None)
        def canjump_index(i):
            if i == len(nums)-1:
                return True
            if i > len(nums)-1:
                return False
            for j in range(1,nums[i]+1):
                if canjump_index(i+j):
                    return True
            return False
        return canjump_index(0)