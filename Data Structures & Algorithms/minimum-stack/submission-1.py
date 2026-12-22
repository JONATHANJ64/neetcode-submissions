class MinStack:
    """
    - Stack is LIFO
        - append elements to the top
        - pop removes the last element aka -1
        - peek looks at the last element aka -1 
    """
    def __init__(self):
        self.stack = []
        self.min_stack = []
    
    def push(self, val: int) -> None:
        self.stack.append(val) # O(1)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val) 

    def pop(self) -> None:
        val = self.stack.pop() # O(1)
        if not self.min_stack or val == self.min_stack[-1]:
            self.min_stack.pop()

    def top(self) -> int:
        # python stacks don't have peek
        return self.stack[-1] # O(1)

    def getMin(self) -> int:
        # return min(self.stack) # O(n)
        return self.min_stack[-1]
