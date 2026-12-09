class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # preventing O(n^2)
        seen = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff not in seen:
                seen[n] = i
            else:
                return [seen[diff], i]