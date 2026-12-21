# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        c=0
        temp=head
        while(temp):
            c+=1
            temp=temp.next
        if(c==n):
            return head.next
        d=c-n-1
        temp1=head
        for i in range(d):
            temp1=temp1.next
        temp1.next=temp1.next.next
        return head