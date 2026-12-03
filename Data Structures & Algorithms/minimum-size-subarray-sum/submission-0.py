class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l, r = 0, 0
        window_sum = 0
        min_length = math.inf

        while r < len(nums):
            window_sum += nums[r]
            
            while window_sum >= target:
                min_length = min(min_length, r - l + 1)
                window_sum -= nums[l]
                l += 1
            
            r += 1

        return min_length if min_length != math.inf else 0