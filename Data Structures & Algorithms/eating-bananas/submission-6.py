class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        max_b = max(piles) # maximum number of b's = max amnt we eat per hour
        l = 1
        r = max_b + 1
        while l <= r:
            k = (l + r)//2
            hours = 0
            for pile in piles:
                rate = pile // k
                if (rate == 0):
                    hours += 1
                else:
                    hours += (pile + k - 1) // k
            if hours <= h:
                r = k - 1
            else:
                l = k + 1
        return l
                
