def countoneszeros(s: str):
    n0, n1 = 0, 0
    for ch in s:
        if ch == '1':
            n1 += 1
        else:
            n0 += 1
    return (n0, n1)

class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        l = len(strs)
        dp = [[[0 for k in range(n + 1)] for j in range(m + 1)] for i in range(l + 1)]
        for i in range(1, l + 1):
            s = strs[i-1]
            counts = countoneszeros(s)
            for j in range(m + 1):
                for k in range(n + 1):
                    dp[i][j][k] = dp[i-1][j][k]
                    if counts[0] <= j and counts[1] <= k:
                        dp[i][j][k] = max(dp[i][j][k],
                        1 + dp[i-1][j-counts[0]][k-counts[1]])
        
        return dp[l][m][n]
