# Last updated: 12/7/2026, 2:55:29 PM
class Solution(object):
    def reverseString(self, s):
       i=0
       j=len(s)-1

       while i<=j :
        s[i],s[j] = s[j],s[i]
        i+=1
        j-=1
        