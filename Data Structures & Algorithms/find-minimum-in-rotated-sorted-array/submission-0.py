class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        boundary_i = -1
        while l <= r:
            mid = (l+r) // 2
            if nums[mid] <= nums[-1]:
                boundary_i = mid
                r = mid - 1
            else:
                l = mid + 1
        return nums[boundary_i]