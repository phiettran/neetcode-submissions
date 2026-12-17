from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        arr = [0] * k # create an array of k elemets
        for i in range(k): 
            max_key = max(freq, key=freq.get)
            arr[i] = max_key 
            freq.pop(max_key) # pop the current max to get next
        return arr
