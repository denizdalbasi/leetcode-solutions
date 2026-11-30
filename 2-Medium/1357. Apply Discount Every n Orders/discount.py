class Cashier:

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.count = 0
        self.prices = {}

        for i in range(len(products)):
            self.prices[products[i]] = prices[i]

    def getBill(self, product, amount):
        self.count += 1
        total = 0

        for i in range(len(product)):
            price = self.prices[product[i]]
            quantity = amount[i]
            total += price * quantity

        if self.count % self.n == 0:
            total = total * (100 - self.discount) / 100

        return total