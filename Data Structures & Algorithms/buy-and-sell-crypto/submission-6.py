class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # find the best time to buy, sell
        best = 0
        l, r = 0, 1 # calculate buy and sell in a sliding window
        while r < len(prices):
            if prices[l] < prices[r]:
                best = max(best, prices[r] - prices[l])
            else:
                l = r
            r += 1
        return best