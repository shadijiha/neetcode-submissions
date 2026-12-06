class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        # k=2
        #
        # [2,4,5,8]
        #    ^ ^

        l, r = 0, 0

        while r < len(arr):
            current = arr[r]
            prev = arr[l]

            while r > 0 and (abs(current - x) < abs(prev - x) or (abs(current - x) == abs(prev - x) and current < prev) ) and r - l + 1 > k:
                l += 1
            
            r += 1
        
        return arr[l:l+k]
                