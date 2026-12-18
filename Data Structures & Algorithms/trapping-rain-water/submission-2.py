class Solution:
    def trap(self, height: List[int]) -> int:
        # min (max_wall[l], max_wall[r])
        # then using that min - current height if 0 on floor you will get that entire number
        # if the number is 0 or less we won't add it to the pot
        # left and right max_wall stay at 0
        pot = 0
        left_wall = right_wall = 0
        n = len(height)
        left_max = [0] * n
        right_max = [0] * n
        
        for i in range(n):
            j = -i - 1 # allows to backtrace

            left_max[i] = left_wall
            right_max[j] = right_wall
            # update wall
            left_wall = max(left_wall, height[i])
            right_wall = max(right_wall, height[j])
        summ = 0
        for i in range(n):
            pot = min(left_max[i], right_max[i]) - height[i]
            if pot > 0:
                summ += pot
        return summ
                