# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        newHead = self.solve(head)
        return newHead

    def solve(self, head):
        if (head is None) or (head.next is None):
            return head
        
        prev = None
        curr = head

        while curr:
            currNext = curr.next
            curr.next = prev
            prev = curr
            curr = currNext
        
        return prev

        