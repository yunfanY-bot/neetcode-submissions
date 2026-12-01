"""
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
"""
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[1] * n for _ in range(m)]
        for i in range(n):
            for j in range(m):
                if i==0 and j==0:
                    continue
                if j == 0:
                    dp[j][i] = dp[j][i-1]
                elif i == 0:
                    dp[j][i] = dp[j-1][i]
                else:
                    dp[j][i] = dp[j-1][i] + dp[j][i-1]
        print(dp)
        return dp[m-1][n-1]