class Solution:
    def isPalindrome(self, s: str) -> bool:
        # case insensitive
        # ignores non- alphanumeric numbers
        new_string = "".join(
            [char for char in s if char.isalnum()]
        )
        left = 0 
        right = len(new_string) - 1
        while left < right:
            if new_string[left].lower() != new_string[right].lower():
                return False
            else:
                right -= 1
                left += 1
        return True

            
