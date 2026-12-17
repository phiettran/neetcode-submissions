class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        chars = [0] * 26
        left = 0
        ans = 0
        for right in range(len(s)):
            cur = s[right] 
            chars[ord(s[right]) - ord('A')] += 1 
            while ((right - left + 1) - max(chars) ) > k:
            # num of characters to be replaced exceeds k
                chars[ord(s[left]) - ord('A')] -= 1
                left += 1
            ans = max(ans, right - left + 1)
        return ans 
            