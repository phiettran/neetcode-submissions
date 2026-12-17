class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        noDupes = set()
        for num in nums:
            noDupes.add(num)
        maxLen=0

        for num in noDupes:
            if (num - 1) in noDupes:
                continue
            length=1
            while (num + length) in noDupes:
                length += 1
            if(length > maxLen):
                maxLen = length
        return maxLen