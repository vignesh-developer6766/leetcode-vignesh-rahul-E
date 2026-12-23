# Last updated: 12/23/2026, 10:00:15 AM
1class Solution:
2    def reverseVowels(self, s: str) -> str:
3        vowels="aeiouAEIOU"
4        s=list(s)
5        left=0
6        right=len(s)-1
7        while left<right:
8            if s[left]not in vowels:
9                left+=1
10            elif s[right]not in vowels:
11                right-=1
12            else:
13                s[left], s[right]=s[right], s[left]
14                left+=1
15                right-=1
16        return "".join(s)                
17        