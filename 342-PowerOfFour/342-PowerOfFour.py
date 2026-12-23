# Last updated: 12/23/2026, 4:00:46 PM
class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n<=0:
            return False
        while n%4==0:
            n=n//4
        return n==1        
        