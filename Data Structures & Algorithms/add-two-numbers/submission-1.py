# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, first: ListNode | None, second: ListNode | None) -> ListNode | None:
        dummy = ListNode(-1)
        temp = dummy
        carry = 0

        while first or second:
            val1 = 0
            if first is not None:
                val1 = first.val
                first = first.next

            val2 = 0
            if second is not None:
                val2 = second.val
                second = second.next

            sum = val1 + val2 + carry
            carry = sum // 10
            rem   = sum % 10

            temp.next = ListNode(rem)
            temp = temp.next
            
        
        if carry > 0:
            temp.next = ListNode(carry)
        
        return dummy.next

