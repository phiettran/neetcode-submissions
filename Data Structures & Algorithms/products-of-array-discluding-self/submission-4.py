class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = 1
        res = [1 for _ in nums]
        for i in range(1, len(nums)):
            prefix *= nums[i - 1]
            res[i] *= prefix
        suffix = 1 
        # loop through the suffixes of each index 
        for i in range(len(nums) - 2, -1, -1): 
            suffix *= nums[i + 1]
            res[i] *= suffix
        # suffix:
        # index 0 = 2 * 4 * 6
        # index 1 = 2 * 4
        # index 2 = 2
        # index 3 = [1]
        return res


    
        