class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        # create a monotonic decreasing stack
            # whenever you land on a number greater, pop until the stack is still   
            # decreasing 

        for i,temp in enumerate(temperatures): # enumerature tempeatures to get index

            while stack and temp > temperatures[stack[-1]]:
                prev = stack.pop()
                res[prev] = i - prev
            stack.append(i)

        return res
