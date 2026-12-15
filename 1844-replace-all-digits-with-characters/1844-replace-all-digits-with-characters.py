def shift(c, x):
    return chr(ord(c) + x)

class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        ans = ""
        for i in range(1, n, 2):
            ans += s[i-1] + shift(s[i-1], int(s[i]))
        if n % 2:
            ans += s[n-1]
        return ans
