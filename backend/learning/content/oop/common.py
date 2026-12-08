from textwrap import dedent

def block(key, kind, ru, uz, code='', output=None, answer='', hint_ru='', hint_uz='', steps=None):
    config={}
    if output is not None: config['output']=output
    if steps is not None: config['steps']=steps
    return dict(key=key,kind=kind,ru=ru,uz=uz,code=dedent(code).strip(),config=config,
                visualization='oop-state' if steps else '',correct_answer=answer,hint_ru=hint_ru,hint_uz=hint_uz)

def lesson(number,slug,title_ru,title_uz,summary_ru,summary_uz,before_ru,before_uz,goals_ru,goals_uz,blocks):
    return dict(number=number,slug=slug,subject='oop',
        ru=dict(title=f'{number} · {title_ru}',summary=summary_ru,prerequisites=before_ru,objectives=goals_ru),
        uz=dict(title=f'{number} · {title_uz}',summary=summary_uz,prerequisites=before_uz,objectives=goals_uz),blocks=blocks)

def step(ru,uz,detail_ru,detail_uz,objects):
    return dict(label_ru=ru,label_uz=uz,detail_ru=detail_ru,detail_uz=detail_uz,
                objects=[dict(name=name,fields=fields) for name,fields in objects])

PRODUCT='''class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price'''
VALID_PRODUCT='''class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if type(value) is not int:
            raise TypeError("Price must be an integer")
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value'''

STOCK_PRODUCT='''class Product:
    currency = "UZS"

    def __init__(self, name, price, stock=0):
        if type(stock) is not int or stock < 0:
            raise ValueError("Invalid stock")
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, quantity):
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Invalid quantity")
        if quantity > self.stock:
            raise ValueError("Not enough stock")
        self.stock -= quantity
        return self.price * quantity

    def __str__(self):
        return f"{self.name}: {self.price} {self.currency}"'''
CART_ITEM='''class CartItem:
    def __init__(self, product, quantity):
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Invalid quantity")
        self.product = product
        self.quantity = quantity

    def subtotal(self):
        return self.product.price * self.quantity'''
SHIPPING_PRODUCT=VALID_PRODUCT+'''

    def shipping_cost(self):
        return 0'''
SHIPPING_TYPES='''class PhysicalProduct(Product):
    def __init__(self, name, price):
        super().__init__(name, price)
        self.requires_shipping = True

    def shipping_cost(self):
        return 5000

class DigitalProduct(Product):
    def shipping_cost(self):
        return 0'''
