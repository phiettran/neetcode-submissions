class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0 # left pointer
        right = len(nums) - 1 # right pointer
        
        while right != left: # loop until they meet
            mid = left + (right - left) // 2 # begin at left and then add how far the midpoint goes
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]



