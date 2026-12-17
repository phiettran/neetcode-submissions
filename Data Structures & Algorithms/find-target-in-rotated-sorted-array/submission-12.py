class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right: # while we havent looked at every part of the array
            mid = left + (right - left) // 2
            if nums[mid] == target:
                return mid
                # if target between the mid and is increasing
            elif nums[mid] <= nums[right]:  # mid-right is increasing
                # if mid-right is increasing, check if target is in that range
                if nums[mid] < target <= nums[right]:
                    left = mid + 1 
                else: # target is not in that range
                    right = mid - 1
            else:  

                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1


        return -1 # didn't find target
        # if we find rotation number
            # we can check if target is in the first half or second half 
        
        