class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minPrice = prices[0]
        maxProfit = 0
        for price in prices:
            currProfit = price - minPrice
            maxProfit = max(currProfit,maxProfit)
            minPrice = min(minPrice,price)
        return maxProfit