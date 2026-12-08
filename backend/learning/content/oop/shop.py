"""Trusted, original classroom example. Never execute submitted learner code."""
from .common import VALID_PRODUCT

SHOP_CLASSES = VALID_PRODUCT + '''

    def shipping_cost(self):
        return 0

class PhysicalProduct(Product):
    def shipping_cost(self):
        return 5000

class DigitalProduct(Product):
    def shipping_cost(self):
        return 0

class CartItem:
    def __init__(self, product, quantity):
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Invalid quantity")
        self.product = product
        self.quantity = quantity

    def subtotal(self):
        return self.product.price * self.quantity

    def total(self):
        return self.subtotal() + self.product.shipping_cost() * self.quantity

    def snapshot(self):
        return {
            "name": self.product.name,
            "unit_price": self.product.price,
            "quantity": self.quantity,
            "unit_shipping": self.product.shipping_cost(),
        }

class Order:
    def __init__(self, lines):
        self.lines = [line.copy() for line in lines]

    def total(self):
        return sum(
            (line["unit_price"] + line["unit_shipping"]) * line["quantity"]
            for line in self.lines
        )

class Cart:
    def __init__(self):
        self.items = []

    def add(self, product, quantity):
        self.items.append(CartItem(product, quantity))

    def total(self):
        return sum(item.total() for item in self.items)

    def checkout(self):
        if not self.items:
            raise ValueError("Cart is empty")
        order = Order([item.snapshot() for item in self.items])
        self.items.clear()
        return order'''

SHOP_DEMO = '''book = PhysicalProduct("Notebook", 15000)
course = DigitalProduct("Course", 50000)
cart = Cart()
cart.add(book, 2)
cart.add(course, 1)
print(cart.total())
order = cart.checkout()
book.price = 17000
print(order.total())
print(len(cart.items))
try:
    cart.checkout()
except ValueError as error:
    print(error)'''
SHOP_PROGRAM = SHOP_CLASSES + '\n\n' + SHOP_DEMO
