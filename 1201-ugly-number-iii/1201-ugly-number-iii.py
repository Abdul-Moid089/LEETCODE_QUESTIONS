import math


class Solution:

  def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
    # Precompute pairwise and triple LCMs
    ab = math.lcm(a, b)
    bc = math.lcm(b, c)
    ac = math.lcm(a, c)
    abc = math.lcm(a, b, c)

    def count_ugly(x: int) -> int:
      # Inclusion-Exclusion Principle to count numbers <= x divisible by a, b, or c
      return (
          (x // a)
          + (x // b)
          + (x // c)
          - (x // ab)
          - (x // bc)
          - (x // ac)
          + (x // abc)
      )

    # Binary search over the guaranteed answer range [1, 2 * 10^9]
    left, right = 1, 2 * 10**9

    while left < right:
      mid = left + (right - left) // 2
      if count_ugly(mid) < n:
        left = mid + 1
      else:
        right = mid

    return left