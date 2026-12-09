class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        ROWS, COLS = len(points), len(points[0])
        dp = [([-math.inf] * (COLS)) for _ in range(ROWS)]

        for c in range(COLS):
            dp[-1][c] = points[-1][c]

        for r in reversed(range(ROWS - 1)):
            for c1 in range(COLS):
                for c2 in range(COLS):
                    dp[r][c1] = max(
                        dp[r][c1],
                        dp[r + 1][c2] - abs(c1 - c2)
                    )
                
                dp[r][c1] += points[r][c1]
        print(dp)
        return max(dp[0])