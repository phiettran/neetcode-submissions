class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        ans = 0
        window_state = set()
        for right in range(len(s)):
            cur = s[right]
            while cur in window_state:
                window_state.remove(s[left])
                left += 1
            window_state.add(cur)
            ans = max(ans, right - left + 1)
        return ans
        