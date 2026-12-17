class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1
        arr = [0] * k
        print(freq.values())
        for i in range(k):
            max_key = max(freq, key=freq.get)
            arr[i] = max_key
            freq.pop(max_key)
        return arr
            

