class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.discount=discount
        self.products=products
        self.prices=prices
        self.c=0
        self.dict1={}
        for i,j in zip(products,prices):
            self.dict1[i]=j

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.c+=1
        t=0
        for i in range(len(product)):
            t+=self.dict1[product[i]]*amount[i]
        if self.c%self.n==0:
            t=t*(100-self.discount)/100
        return t


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)