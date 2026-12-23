class Solution:
    def appealSum(self, s: str) -> int:
        last_pos = {}
        cur = 0
        total = 0
        for i, ch in enumerate(s):
            cur += i - last_pos.get(ch, -1)
            last_pos[ch] = i
            total += cur
        return total