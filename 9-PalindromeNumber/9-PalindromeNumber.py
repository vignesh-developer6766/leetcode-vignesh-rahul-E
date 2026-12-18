# Last updated: 12/18/2026, 11:07:00 AM
1class Solution(object):
2    def isPalindrome(self, x):
3        if x<0:
4            return False
5        s=0
6        n=x
7        while x>0:
8            r=x%10
9            s=(s*10)+r
10            x=x/10
11        return n==s      
12       
13        