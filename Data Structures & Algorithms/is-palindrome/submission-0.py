class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        # if part of the substr is a space/question, remove 
        s = "".join([char for char in s if char.isalnum()])

        left, right = 0, len(s) - 1
        while left < right: 
            if s[left].lower() == s[right].lower():
                left += 1
                right -= 1
            else: 
                return False 
        return True
