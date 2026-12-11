class Solution:
    def countDigitOne(self, n: int) -> int:
        count = 0
        place = 1

        while place <= n:
            high = n // (place * 10)
            current = (n // place) % 10
            low = n % place

            if current > 1:
                count += (high + 1) * place
            elif current == 1:
                count += high * place + low + 1
            else:
                count += high * place

            place *= 10

        return count