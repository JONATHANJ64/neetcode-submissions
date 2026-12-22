class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # revers polish - number_1, number_2, operator
        # handle operators '+', '-', '*', and '/'
        stack = []
        operators = {"+", "*", "-", "/"}
        for token in tokens:
            if token in operators:
                num_2 = stack.pop()
                num_1 = stack.pop()
                if token == "+":
                    stack.append(num_2 + num_1)
                elif token == "*":
                    stack.append(num_2 * num_1)
                elif token == "-":
                    stack.append(num_1 - num_2)
                elif token == "/":
                    stack.append(int(num_1 / num_2))
            else:
                stack.append(int(token))
        return stack[0]