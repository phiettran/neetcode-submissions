class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        left = 0
        ans = 0
        window_state = set()

        for right in range(len(s)):
            curr = s[right]

            while curr in window_state:
                window_state.remove(s[left])
                left += 1
            window_state.add(curr)
            ans = max(ans, right - left + 1)
        return ans