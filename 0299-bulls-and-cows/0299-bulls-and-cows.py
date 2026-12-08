from collections import Counter


class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = 0
        cows = 0
        secret_counts = Counter()
        guess_counts = Counter()

        for s, g in zip(secret, guess):
            if s == g:
                bulls += 1
            else:
                secret_counts[s] += 1
                guess_counts[g] += 1

        for digit, count in guess_counts.items():
            cows += min(count, secret_counts[digit])

        return f"{bulls}A{cows}B"