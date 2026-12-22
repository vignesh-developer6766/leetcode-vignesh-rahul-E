# Last updated: 12/22/2026, 3:54:16 PM
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        return n > 0 and (n & (n - 1)) == 0
