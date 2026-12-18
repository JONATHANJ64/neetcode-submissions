class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # prices[i] is the price of NeetCoin on the ith day.
        # choose buy and choose sell
        # maxProfit
        maxProfit = 0
        l, r = 0, 1
        while r < len(prices):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                maxProfit = max(maxProfit, profit)
            else:
                l = r # new lowest price
            r += 1
        return maxProfit