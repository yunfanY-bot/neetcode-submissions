class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        b = prices[0]
        p = 0
        for i in range(len(prices)):
            if prices[i] < b:
                b = prices[i]
            else:
                p = max(p, prices[i]-b)
        return p




        