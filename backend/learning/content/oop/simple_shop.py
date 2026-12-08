"""Teaching-only console shop. No ABC, payments, snapshots, DB or operator overloads.
The same source fragments are taught in43–44 and assembled in45.
Prices and quantities in examples are integers; validation covers positivity only.
"""
PRODUCT='''class Product:
    def __init__(self, name, price):
        self.name = name
        self.set_price(price)

    def set_price(self, price):
        if price <= 0:
            raise ValueError("Price must be positive")
        self.price = price

    def __str__(self):
        return f"{self.name} — {self.price} UZS"

    def delivery_cost(self):
        return 0'''
TYPES='''class PhysicalProduct(Product):
    def __init__(self, name, price, weight_kg):
        super().__init__(name, price)
        self.weight_kg = weight_kg

    def delivery_cost(self):
        return 5000


class DigitalProduct(Product):
    def delivery_cost(self):
        return 0'''
CART='''class Cart:
    def __init__(self):
        self.items = []

    def add(self, product, quantity=1):
        if quantity < 1:
            raise ValueError("Count must be at least 1")
        self.items.append((product, quantity))

    def total(self):
        result = 0
        for product, quantity in self.items:
            result += product.price * quantity
            result += product.delivery_cost()
        return result

    def show(self):
        if not self.items:
            print("Cart is empty")
            return
        for product, quantity in self.items:
            print(f"{product} x {quantity}, delivery: {product.delivery_cost()} UZS")
        print(f"Total: {self.total()} UZS")'''
SHOP_CLASSES=PRODUCT+'\n\n\n'+TYPES+'\n\n\n'+CART
DEMO='''book = PhysicalProduct("Book", 10000, 0.5)
course = DigitalProduct("Python Course", 30000)
cart = Cart()
cart.add(book, 2)
cart.add(course)
cart.show()'''
DEMO_OUTPUT='Book — 10000 UZS x 2, delivery: 5000 UZS\nPython Course — 30000 UZS x 1, delivery: 0 UZS\nTotal: 55000 UZS\n'
