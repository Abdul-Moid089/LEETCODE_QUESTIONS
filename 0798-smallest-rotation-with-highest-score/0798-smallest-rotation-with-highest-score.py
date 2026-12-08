class Solution:
    def bestRotation(self, nums: list[int]) -> int:
        n = len(nums)
        diff = [0] * (n + 1)
        for i, val in enumerate(nums):
            lo = (i + 1) % n
            hi = (i - val + n) % n + 1
            diff[lo] += 1
            diff[hi] -= 1
            if lo > hi:
                diff[0] += 1
        best_k = 0
        best_score = -1
        curr = 0
        for k in range(n):
            curr += diff[k]
            if curr > best_score:
                best_score = curr
                best_k = k
        return best_k