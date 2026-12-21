class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # maxProfit prices[r] - prices[l]
        # sliding window to find maxProfit
        best = 0
        l, r = 0, 1
        while r < len(prices):
            if prices[l] < prices[r]:
                best = max(best, prices[r] - prices[l])
            else:
                l = r
            r += 1
        return best