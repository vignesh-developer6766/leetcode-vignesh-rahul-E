# Last updated: 12/23/2026, 4:00:48 PM
class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n<=0:
            return False
        while n%3==0:
            n=n//3
        return n==1        
        