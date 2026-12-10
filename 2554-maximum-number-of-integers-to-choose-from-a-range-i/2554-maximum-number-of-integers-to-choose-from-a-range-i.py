class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        a=set(banned)
        b=[]
        for i in range(1,n+1):
            if i not in a:
                b.append(i)
        s,c=0,0
        for i in range(len(b)):
            s+=b[i]
            if(s<=maxSum):
                c+=1
            else:
                break
        return c

