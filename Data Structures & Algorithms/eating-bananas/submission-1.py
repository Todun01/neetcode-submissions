class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        l, r = 1, max(piles)
        res = float('inf')
        while l <= r:
            k = (l + r)//2
            hours = 0
            for p in piles:
                hours += (p/k).__ceil__()
            print(hours)
            if hours <= h:
                r = k - 1
                res = min(res, k)
            else:
                l = k + 1
        return res
