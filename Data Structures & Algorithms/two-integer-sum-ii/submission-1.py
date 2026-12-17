class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # target 
        # array is sorted (non-decreasing order): ex. 1, 2, 3, 4
        # one valid solution always
        # 2 pointers, left and right, so we can keep track of whether target indexes should be higher or lower.

        left = 0
        right = len(numbers) - 1
        while left < right:
            res = numbers[left] + numbers[right]
            if res == target:
                return [left + 1, right + 1]
            elif res < target:
                left += 1
            else: 
                right -= 1