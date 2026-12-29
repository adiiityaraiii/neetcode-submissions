# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverse(self, head):
        if head is None or head.next is None:
            return head
        
        prev = None
        curr = head

        while curr:
            currNext = curr.next
            curr.next = prev
            prev = curr
            curr = currNext
        
        return prev

    def reorderList(self, head: ListNode | None) -> None:
        if head.next is None:
            return
        
        slow = head
        fast = head

        # trying to find the middle node
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        secondHead = slow.next
        slow.next = None

        secondHead = self.reverse(secondHead)

        first  = head
        second = secondHead

        while first and second:
            firstNext = first.next
            first.next = second
            
            secondNext = second.next
            second.next = firstNext

            first  = firstNext
            second = secondNext
        

        

        
        