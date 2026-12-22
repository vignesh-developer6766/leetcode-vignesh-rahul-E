# Last updated: 12/22/2026, 11:42:42 AM
1class Solution:
2    def addDigits(self, num: int) -> int:
3        if num==0:
4            return 0
5        elif num%9==0:
6            return 9
7        else:
8            return num % 9        
9      
10
11        