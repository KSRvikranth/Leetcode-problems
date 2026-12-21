# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        c1,c2=0,0
        tempa=headA
        tempb=headB
        while(tempa!=None):
            c1+=1
            tempa=tempa.next
        while(tempb!=None):
            c2+=1
            tempb=tempb.next
        tempa1=headA
        tempb1=headB
        if(c1>c2):
            a=c1-c2
            for i in range(a):
                tempa1=tempa1.next
        elif(c1<c2):
            a=c2-c1
            for i in range(a):
                tempb1=tempb1.next
        while(tempa1!=None and tempb1!=None):
            if(tempa1==tempb1):
                return tempa1
            tempa1=tempa1.next
            tempb1=tempb1.next
        return None
