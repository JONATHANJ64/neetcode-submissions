class Solution:
    def isValid(self, s: str) -> bool:
        parentheses = {
            ')':'(',
            ']':'[',
            '}':'{',
        }
        """
        - valid if
            - open + close bracket
            - open brackets closed in order
            - same type
        """
        stack = []
        for char in s:
            if char in parentheses:
                if stack and stack[-1] == parentheses[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        return not stack 