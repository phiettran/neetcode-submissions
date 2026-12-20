class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = "".join([char for char in s if char.isalnum()])
        
        left = 0
        right = len(clean) - 1
        while left < right:
            if clean[left].lower() != clean[right].lower():
                return False
            else:
                right -= 1
                left += 1
        return True