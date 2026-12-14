class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = copy.deepcopy(grid)
        print(dp)
        res = 0
        for i in range(m - 2, -1, -1):
            for j in range(1, n - 1):
                if grid[i][j] == 1:
                    dp[i][j] = 1 + min(dp[i+1][j-1], dp[i+1][j], dp[i+1][j+1])
                    res += (dp[i][j] - 1)
        dp = copy.deepcopy(grid)
        for i in range(1, m):
            for j in range(1, n - 1):
                if grid[i][j] == 1:
                    dp[i][j] = 1 + min(dp[i-1][j-1], dp[i-1][j], dp[i-1][j+1])
                    res += (dp[i][j] - 1)

        return res
