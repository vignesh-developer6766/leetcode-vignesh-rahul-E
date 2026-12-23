# Last updated: 12/23/2026, 3:55:25 PM
1class Solution:
2    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
3        dict1={}
4        dict2={}
5        for i in list1:
6            dict1[i]=list1.index(i)
7        for j in list2:
8            dict2[j]=list2.index(j)  
9        merged= {key: dict1.get(key, 0) + dict2.get(key, 0) for key in set(dict1) if key in dict2}
10        min_value = min(merged.values())
11        mini = [key for key, value in merged.items() if value == min_value]
12        return mini   
13              
14
15
16
17
18                
19        
20        