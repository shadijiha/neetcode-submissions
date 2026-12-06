class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x
            
        l, r = 1, x // 2

        while l <= r:
            m = ((r - l) // 2) + l

            if m * m == x:
                return m
            elif m * m > x:
                r = m - 1
            else:
                l = m + 1
        
        return r