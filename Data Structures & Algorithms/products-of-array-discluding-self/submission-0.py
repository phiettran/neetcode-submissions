class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = [1 for _ in nums]
        Lcur = 1
        for i in range(1, len(nums)):
            Lcur *= nums[i - 1]
            ans[i] *= Lcur
        right = [1 for _ in nums]
        rCur = 1
        for i in range(len(nums) -2, -1, - 1):
            rCur *= nums[i + 1]
            ans[i] *= rCur
        return ans


        # 1, 2, 4, 6 

        # left = 
        # 0
        # 1 
        # 1 * 2
        # 1 * 2 * 4 
        # 1 1 2 8 
        right = [1] * len(nums) 
        
        