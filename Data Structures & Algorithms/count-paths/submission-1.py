from functools import lru_cache

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        @lru_cache(None)
        def dfs(i, j):
            if i >= m or j >= n or i < 0 or j < 0:
                return 0
            if i==m-1 and j == n -1:
                return 1
            res = 0
            for d1, d2 in ((1, 0), (0, 1)):
                res+=dfs(i+d1, j+d2)
            return res

        return dfs(0, 0)
        