class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # You are given an integer array prices where prices[i] is the price of NeetCoin on the ith day
        # You may choose a single day to buy one NeetCoin and choose a different day in the future to sell it.
        # Return the maximum profit you can achieve.
        max_profit = 0

        min_price = prices[0]

        for i in range(len(prices)):
            min_price = min(prices[i], min_price)
            profit = prices[i] - min_price
            max_profit = max(max_profit, profit)
        return max_profit