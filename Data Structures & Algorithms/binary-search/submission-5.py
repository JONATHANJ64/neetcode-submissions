class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # nums List, Target int
        # O(logn)
        l, r = 0, len(nums) - 1
        while l <= r:
            # find mid
            mid = (l + r) // 2
            # if or move
            if nums[mid] == target:
                return mid
            elif nums[mid] <= target:
                l = mid + 1
            else:
                r = mid - 1
        return -1