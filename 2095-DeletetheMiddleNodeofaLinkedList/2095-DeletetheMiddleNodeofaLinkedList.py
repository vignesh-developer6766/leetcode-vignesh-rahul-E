# Last updated: 12/23/2026, 9:37:19 AM
1# Definition for singly-linked list.
2# class ListNode:
3#     def __init__(self, val=0, next=None):
4#         self.val = val
5#         self.next = next
6
7class Solution:
8    def deleteMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
9        if not head.next:
10            return None
11
12        slow, fast = head, head.next.next
13
14        while fast and fast.next:
15            slow = slow.next
16            fast = fast.next.next
17
18        slow.next = slow.next.next
19        return head