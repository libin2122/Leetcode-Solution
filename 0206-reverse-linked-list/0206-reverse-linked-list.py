# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, c: ListNode | None) -> ListNode | None:
        a=None
        b=c
        while b:
            d=b.next
            b.next=a
            a=b
            b=d
        return a
         