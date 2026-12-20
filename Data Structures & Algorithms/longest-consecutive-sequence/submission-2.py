class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        noDupes = set()
        for num in nums:
            noDupes.add(num)
        maxLen = 0
        for i,num in enumerate(noDupes):
            if (num - 1) in noDupes:
                continue
            else:
                length = 0
                while (num + length) in noDupes:
                    length += 1 
            maxLen = max(length, maxLen)
        return maxLen
