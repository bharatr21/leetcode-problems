class Solution:
    def tallestBillboard(self, rods: list[int]) -> int:
        s, n = sum(rods), len(rods)
        dp = []
        for i in range(n + 1):
            dp.append([float("-inf")] * (2 * s + 1))
    
        dp[0][s] = 0
        for i in range(1, n + 1):
            for j in range(-s, s + 1):
                w = rods[i - 1]
                dp[i][j + s] = dp[i - 1][j + s]
                if j + s + w <= 2 * s:
                    dp[i][j + s] = max(dp[i][j + s], dp[i - 1][j + s + w])
                if j + s - w >= 0:
                    dp[i][j + s] = max(dp[i][j + s], dp[i - 1][j + s - w] + w)

        return dp[n][s]
