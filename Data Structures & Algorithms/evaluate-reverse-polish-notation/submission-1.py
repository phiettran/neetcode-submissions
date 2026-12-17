class Solution:
    ops ={
        "+": lambda a,b: a + b,
        "-": lambda a,b: a - b,
        "*": lambda a,b: a * b,
        "/": lambda a,b: int(a / b) 
        }
    # ops[operator](num1, num2) 
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        ans = 0
        for char in tokens:
            # if it is a number 
            if char in self.ops:
                num2 = stack.pop()
                num1 = stack.pop()
                stack.append(self.ops[char](num1, num2))
            else:
                stack.append(int(char))
        return stack[0]
        