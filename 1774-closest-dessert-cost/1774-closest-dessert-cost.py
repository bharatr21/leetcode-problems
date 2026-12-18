class Solution:
    def closestCost(self, baseCosts: list[int], toppingCosts: list[int], target: int) -> int:
        m, n = len(toppingCosts), len(baseCosts)
        best_over = max(baseCosts) + 2 * sum(toppingCosts)
        best_under = -best_over
        for b in baseCosts:
            if b > target:
                best_over = min(best_over, b)
        rng = max(best_over, target)
        dp = [False] * (rng + 1)
        for b in baseCosts:
            if b <= rng:
                dp[b] = True
        for t in toppingCosts:
            for cost in range(rng, -1, -1):
                reach = dp[cost]
                if cost >= t:
                    reach = reach or dp[cost - t]
                if cost >= 2 * t:
                    reach = reach or dp[cost - 2 * t]
                dp[cost] = reach
        for c in range(target, -1, -1):
            if dp[c]:
                best_under = c
                break
        for c in range(target + 1, rng):
            if dp[c]:
                best_over = c
                break
        
        print(best_under, best_over)
        return best_under if (target - best_under) <= (best_over - target) else best_over


