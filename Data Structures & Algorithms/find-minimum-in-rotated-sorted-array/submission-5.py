class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1

        while right != left:

            mid = left + (right - left) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            # if midpoint is larger, the rotation is somewhere ahead
            else:
                right = mid
            # if midpoint is smaller,  rotation is somewhere behind 

            
        return nums[left]

        # you can find min if you can find how many times it was rotated

        # binary search -> if the number is still non-decreasing, check the left
        # if it is non-increaisng, 