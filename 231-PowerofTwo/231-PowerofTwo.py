# Last updated: 12/22/2026, 11:34:07 AM
1class Solution:
2    def isPowerOfTwo(self, n: int) -> bool:
3        return n > 0 and (n & (n - 1)) == 0
4