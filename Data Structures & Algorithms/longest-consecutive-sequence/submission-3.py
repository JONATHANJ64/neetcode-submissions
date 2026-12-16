class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # longestConsecutive sequence of nums
        # sequence must be unique and incrmeneting by 1
        num_set = set(nums)
        longest = 0
        for num in num_set:
            if num - 1 not in num_set:
                count = 1
                current = num
                while current + 1 in num_set:
                    count += 1
                    current += 1
                longest = max(longest, count)
        return longest