class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        if n <= 1:
            return 0

        is_pal = [[False] * n for _ in range(n)]
        for i in range(n):
            is_pal[i][i] = True
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                if s[i] == s[j]:
                    is_pal[i][j] = True if length == 2 else is_pal[i + 1][j - 1]

        cuts = [0] * n
        for i in range(n):
            if is_pal[0][i]:
                cuts[i] = 0
            else:
                cuts[i] = i
                for j in range(1, i + 1):
                    if is_pal[j][i]:
                        cuts[i] = min(cuts[i], cuts[j - 1] + 1)

        return cuts[-1]