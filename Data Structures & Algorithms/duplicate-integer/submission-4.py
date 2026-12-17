class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dupes = set()

        for i in range(len(nums)):
            dupes.add(nums[i])
        
        if len(dupes) != len(nums):
            return True
        else:
            return False