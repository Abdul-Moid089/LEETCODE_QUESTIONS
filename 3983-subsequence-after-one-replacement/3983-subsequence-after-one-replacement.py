class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        pref = [-1] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i] = j
            j += 1

        if pref[n - 1] != -1:
            return True

        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        for i in range(n):
            left_bound = pref[i - 1] if i > 0 else -1
            if i > 0 and left_bound == -1:
                continue

            right_bound = suff[i + 1] if i < n - 1 else m
            if i < n - 1 and right_bound == -1:
                continue

            if right_bound - left_bound > 1:
                return True

        return False