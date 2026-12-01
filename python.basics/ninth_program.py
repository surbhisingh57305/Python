class Order:
    def __init__(self,item,price):
        self.item = item
        self.price = price
    def __gt__(self,order2):
        return self.price>order2.price

ordr1 = Order("soap",75)
ordr2 = Order("shampoo",99)
print(ordr1>ordr2)