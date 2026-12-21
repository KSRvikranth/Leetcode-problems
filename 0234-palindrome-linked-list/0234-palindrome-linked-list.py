# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        a=[]
        fast=head
        slow=head
        while(fast!=None and fast.next!=None):
            fast=fast.next.next
            a.append(slow.val)
            slow=slow.next
        temp=head
        c=0
        while(temp!=None):
            c+=1
            temp=temp.next
        if(c%2==0):
            while(slow!=None):
                if slow.val==a[-1]:
                    a.pop()
                slow=slow.next
            if(len(a)==0):
                return True
            else:
                return False
        elif(c%2!=0):
            slow=slow.next
            while(slow!=None):
                if slow.val==a[-1]:
                    a.pop()
                slow=slow.next
            if(len(a)==0):
                return True
            else:
                return False
        

            