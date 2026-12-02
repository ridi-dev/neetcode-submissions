class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        import math

        def valid(k: int) -> bool:
            hours = 0
            for p in piles:
                hours += math.ceil(p / k)
                if hours > h:
                    return False
                # not eating fast enough
                
            # eating fast enough
            return True
        
        m = max(piles)
        if len(piles) == h:
            return m


        l = math.ceil(sum(piles) / h)
        r = m
        last_k = m

        while l <= r:
            mid = (l + r) // 2
            if valid(mid):
                last_k = mid
                r = mid - 1
            else:
                l = mid + 1

        return last_k
