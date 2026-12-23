# Last updated: 12/23/2026, 3:45:41 PM
1class Solution:
2    def isPowerOfThree(self, n: int) -> bool:
3        if n<=0:
4            return False
5        while n%3==0:
6            n=n//3
7        return n==1        
8        