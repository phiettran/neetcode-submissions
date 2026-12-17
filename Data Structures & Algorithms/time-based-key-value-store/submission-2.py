class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # if the key was not added, add empty list
        if key not in self.store: 

            self.store[key] = []
        # add the key, and add a list:
        # index 0 - value
        # index 1 - timestamp 
        self.store[key].append([value, timestamp])
    def get(self, key: str, timestamp: int) -> str:
        ans = "" 
        values = self.store.get(key, [])
        left, right = 0, len(values) - 1
        while left <= right:
            mid = left + (right - left) // 2
             # check if current timestamp is <= given val
            if values[mid][1] <= timestamp:
                ans = values[mid][0] # ans = value
                # because we found a matching value, 
                # we can look if theres a larger number
                left = mid + 1 
            else: 
                right = mid - 1
                # if theres no matching value,
                # we check everything lower

        return ans
