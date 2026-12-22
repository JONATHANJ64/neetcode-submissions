from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # sliding window size k - fixed
        # move array left and right pointer
        # return list of maximum elements

        """
        maxes = []
        window = nums[0:k - 1]
        for r in range(k - 1, len(nums)):
            l = r - k + 1
            window = nums[l:r + 1]
            maxes.append(max(window))
        return maxes
        """
        # ^ this works but I get time limit exceeded
        # we need to implement Monotic Queue 
        queue = deque()
        maxes = []

        for r in range(len(nums)):
            # remove indicies outside current window
            if queue and queue[0] < r - k + 1:
                queue.popleft()
            # remover smaller elements from back
            while queue and nums[queue[-1]] < nums[r]:
                queue.pop()
            queue.append(r)

            # first window of size k is reached, record the max (at front of deque)
            if r >= k - 1:
                maxes.append(nums[queue[0]])
        return maxes