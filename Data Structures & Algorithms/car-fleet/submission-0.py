class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        # say we mapped out all of the positions.
        # looking at a number line perspective, we can tell 
        # if a car will reach the car ahead if its speed is
        # greater than the car in front 

        # start with a sorted array so we have them in this number line perspective

        cars = sorted(zip(position,speed), reverse=True)
        stack = []
        # go through each car 
        prevTime = 0
        fleets = 0
        for pos, speed in cars: 
            # time it takes 
            time = (target - pos) / speed
            if time > prevTime:
                prevTime = time
                fleets += 1
        return fleets




