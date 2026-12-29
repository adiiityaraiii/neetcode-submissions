# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        temp = head
        while temp and n > 0:
            temp = temp.next
            n = n - 1
        
        if temp is None:
            return head.next
        
        node = head
        while temp.next:
            temp = temp.next
            node = node.next
        
        node.next = node.next.next

        return head
        