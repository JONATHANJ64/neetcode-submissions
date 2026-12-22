class MinStack:
    """
    - Stack is LIFO
        - append elements to the top
        - pop removes the last element aka -1
        - peek looks at the last element aka -1 
    """
    def __init__(self):
        self.stack = []
    
    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        # python stacks don't have peek
        return self.stack[-1]

    def getMin(self) -> int:
        return min(self.stack)