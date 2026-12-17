class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        # max banana pile can be eaten within h hours
        # [ex: 25, 10, 23, 4 ] h = 4 
            # max = 25 = k 
            # we can eat all banans with k = 25 bananas per hour in  4 hours 
        low, maxK = 1, max(piles)
        ans = maxK

        while low <= maxK:
            k = ( low + maxK ) // 2 
            hours = 0
            for pile in piles: 
                hours += math.ceil(pile / k)
            if hours <= h:
                ans = min(ans, k)
                maxK = k - 1
            else:
                low = k + 1
        return ans         





        