class Solution:
    def isValid(self, s: str) -> bool:
        stack = [] 
        match = {
            ')' : '(',
            ']' : '[',
            '}' : '{'
        } 
        # loop through characters
        for char in s:
            if char in match:
                if stack and stack[-1] == match[char]: # if stack isnt empty and top is a match
                    stack.pop()
                else: 
                    return False
            else:
                stack.append(char)

        return len(stack) == 0