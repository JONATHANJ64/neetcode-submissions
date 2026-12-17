class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # two pointer approach - need sort
        # cycle pointer i to get l - 1 value
        # o(n^2) time and O(n) space
        output = []
        nums.sort()
        for i in range(len(nums) - 2): # since we have two places
            # smallest number greater than 0 means it wont work
            if nums[i] > 0:
                break
            # remove duplicates
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l, r = i + 1, len(nums) - 1

            while l < r:
                values = [nums[i], nums[l], nums[r]]
                if sum(values) == 0:
                    output.append(values)
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                elif sum(values) < 0:
                    l += 1
                else:
                    r -= 1
        return output