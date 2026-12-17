class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # two pointer with incremental i
        # distinct characters means skip over dupes
        output = []
        nums.sort()

        for i in range(len(nums) - 2): # second to last elemtn
            if nums[i] > 0: # if smallest
                break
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