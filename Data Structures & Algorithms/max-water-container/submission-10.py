class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        maxA = 0
        while left < right: 
            height = min(heights[left], heights[right])
            length = right - left
            maxA = max(height * length, maxA)
            print(height)

            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1
        
        return maxA