class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        ROWS, COLS = len(s), len(s)
        dp = [([0] * (COLS + 1)) for _ in range(ROWS + 1)]

        s1, s2 = s, s[::-1]

        for r in reversed(range(ROWS)):
            for c in reversed(range(COLS)):
                
                if s1[r] == s2[c]:
                    dp[r][c] = 1 + dp[r + 1][c + 1]
                else:
                    dp[r][c] = max(dp[r][c + 1], dp[r + 1][c])

        return dp[0][0]

        