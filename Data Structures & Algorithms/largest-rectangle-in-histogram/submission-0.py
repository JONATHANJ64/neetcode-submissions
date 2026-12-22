class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # Store pairs of (start_index, height) in increasing order of height
        stack = [] 
        largest = 0
        
        for i, h in enumerate(heights):
            start = i
            
            # If the current bar is shorter than the bar on top of the stack,
            # the taller bar can no longer extend to the right.
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                # Width is current index minus the start index of the popped bar
                width = i - index
                largest = max(largest, height * width)
                # The current shorter bar can extend backwards to where the popped bar started
                start = index
                
            stack.append((start, h))
            
        # Calculate areas for remaining bars that extended all the way to the end
        n = len(heights)
        for index, height in stack:
            width = n - index
            largest = max(largest, height * width)
            
        return largest
