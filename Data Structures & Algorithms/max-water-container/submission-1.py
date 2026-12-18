class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # int array heights
        # find max water
        # we don't care about the bars in between imagine these are walls of a bucket rather

        # area = heights(min of two walls) * distance between them r - l
        l, r = 0, len(heights) - 1
        largest = 0
        while l < r:
            area = min(heights[l], heights[r]) * (r - l)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
            # a bit greedy
            largest = max(largest, area)

        return largest