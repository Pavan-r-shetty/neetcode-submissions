class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxp = 0
        lowest = prices[0]

        for p in prices:
            
            
            profit = p-lowest

            maxp = max(maxp, profit)
            lowest = min(lowest, p)
        return maxp