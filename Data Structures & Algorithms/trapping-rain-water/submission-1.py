class Solution:
    def trap(self, height: List[int]) -> int:
        prefixLeft = [0] * len(height)
        prefixRight = [0] * len(height)

        for i in range(len(height)):
            if i == 0:
                prefixLeft[i] = height[i]
                continue
            prefixLeft[i] = max(prefixLeft[i - 1], height[i])
        
        for i in reversed(range(len(height))):
            if i == len(height) - 1:
                prefixRight[i] = height[i]
                continue
            prefixRight[i] = max(prefixRight[i + 1], height[i])

        result = 0

        for i in range(len(height)):
            result += min(prefixLeft[i], prefixRight[i]) - height[i]

        return result