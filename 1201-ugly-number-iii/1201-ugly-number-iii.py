
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def factors(n):
            t=((n//a) + (n//b) + (n//c) - (n//math.lcm(a,b)) - (n//math.lcm(b,c)) - (n//math.lcm(a,c)) + (n//math.lcm(a,b,c)))
            return t
        l=1
        r=2*(10**9)
        while(l<r):
            mid=((l+r)//2)
            if(factors(mid)>=n):
                r=mid
            else:
                l=mid+1
        return l
        