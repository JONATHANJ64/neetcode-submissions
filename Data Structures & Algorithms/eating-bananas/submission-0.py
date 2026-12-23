class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # piles - numbers of bananas in each pile[i]
        # h - hours to eat bananas
        # min int k such that you can eat all bananas within that hour
        # you can not move piles per hour
        # thinking min and max - min - 1 max - 4
        l, r = 1, max(piles)
        res = r # start with max
        while l <= r:
            mid = (l + r) // 2
        
            # total hours
            total_hours = 0
            for pile in piles:
                total_hours += (pile + mid - 1) // mid
                
            if total_hours <= h:
                res = mid
                r = mid - 1
            else:
                l = mid + 1
        return res