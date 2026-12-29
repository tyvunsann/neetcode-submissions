class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        minPrice = prices[0]

        for p in range(len(prices)):
            minPrice = min(prices[p], minPrice)
            profit = prices[p] - minPrice
            maxProfit = max(profit, maxProfit)
        return maxProfit