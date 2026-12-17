class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # iterate through the prices array 
        minBuy = prices[0]
        maxSell = 0
        maxProfit = 0
        for price in prices:
            profit = price - minBuy
            if price < minBuy:
                minBuy = price

            maxProfit = max(maxProfit, profit)
        return maxProfit