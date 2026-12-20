class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # if target is lower than indexes:  index2 moves down

        # elif target is higher than indexes: index1 moves up

        left = 0 
        right = len(numbers) - 1

        while left < right: 
            curSum = numbers[left] + numbers[right]
            if curSum == target:
                return [left + 1, right + 1]
            elif target < curSum:
                right -= 1
            else: 
                left += 1