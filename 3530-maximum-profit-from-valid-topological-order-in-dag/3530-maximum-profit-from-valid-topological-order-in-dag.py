from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            score.sort()
            return sum(s * (i + 1) for i, s in enumerate(score))

        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        for mask in range(size):
            cur = dp[mask]
            if cur == -1:
                continue
            pos = mask.bit_count() + 1
            for i in range(n):
                if not (mask & (1 << i)) and (mask & prereq[i]) == prereq[i]:
                    nmask = mask | (1 << i)
                    val = cur + score[i] * pos
                    if val > dp[nmask]:
                        dp[nmask] = val

        return dp[size - 1]