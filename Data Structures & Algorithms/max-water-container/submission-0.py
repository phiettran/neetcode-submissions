class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        left = 0
        right = len(heights) - 1
        maxArea = 0
        while left <= right: # while we havent bumped into eachother
            curMax = ( min(heights[left], heights[right]) ) * (right - left)
            # if left is greater, move the right ptr
            if heights[left] >= heights[right]:
                right -= 1
            else: # else move the left ptr
                left += 1 
            maxArea = max(curMax, maxArea)


        # max area is min height * (right - left) 

        return maxArea # return the running max