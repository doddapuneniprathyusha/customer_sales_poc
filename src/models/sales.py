class Sale:
    def __init__(self, sid, customer, product, quantity):
        self.sid = sid
        self.customer = customer
        self.product = product
        self.quantity = quantity

    def total_amount(self):
        return self.product.price * self.quantity