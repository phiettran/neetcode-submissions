class MinStack:

    def __init__(self):
        self.stack = []
        self.minHis = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minHis:
            if val <= self.minHis[-1]:
                self.minHis.append(val)
        else: 
            self.minHis.append(val)
        


    def pop(self) -> None:
        if self.stack:
            cur = self.stack.pop()
            if(self.minHis and cur == self.minHis[-1]):
                self.minHis.pop()
        
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
            return self.minHis[-1] if self.minHis else 0
