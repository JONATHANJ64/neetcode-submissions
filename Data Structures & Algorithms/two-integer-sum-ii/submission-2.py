class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # numbers sorted in increasing order
        # index1 and index #2 can not be equal
        # O(1) space - can't use set
        # 2pt approach
        l = 0
        r = len(numbers) - 1
        while l < r:
            _sum = numbers[l] + numbers[r]
            if _sum == target:
                return [l + 1, r + 1]
            elif _sum < target:
                l += 1
            else:
                r -= 1