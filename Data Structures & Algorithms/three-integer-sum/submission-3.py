class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # two pointer approach - but with 3rd item
        # any order, distinct, sum of 0
        nums.sort()
        output = []
        for i in range(len(nums) - 2):
            if nums[i] > 0:
                break
            # Skip duplicate values for the fixed first
            if i > 0 and nums[i] == nums[i - 1]: 
                continue 
            l, r = i + 1, len(nums) - 1
            while l < r: 
                _sum = nums[i] + nums[l] + nums[r]
                if _sum == 0:
                    output.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                elif _sum < 0:
                    l += 1
                else:
                    r -= 1
        return output