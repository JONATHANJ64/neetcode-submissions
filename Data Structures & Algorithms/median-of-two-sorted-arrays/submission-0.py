import statistics
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # brute force - merge arrays then find median
        return float(statistics.median(nums1 + nums2))
        # O(log(m+n)) - binary search on nums1 and nums2