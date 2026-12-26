from itertools import product
from unittest import result


class Product:


    quantity_Product = 0

    def __init__(self, name: str, description: str, price: float | int, quantity: int):
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @classmethod
    def new_product(cls, dict_product: dict):
        name = dict_product["name"]
        description = dict_product["description"]
        price = dict_product["price"]
        quantity = dict_product["quantity"]

        res = cls(name,description,price,quantity)

        return res

    @property
    def price(self):
        return self.__price


    @price.setter
    def price(self, value):
        if value <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        else:
            self.__price = value


    def __str__(self):
        price = self.price
        return f"{self.name}, {price} руб. Остаток: {self.quantity} шт."


    def __add__(self, other):
        if not isinstance(other, Product):
            return NotImplemented

        return self.price * self.quantity + other.price * other.quantity



class Category:

    product_count = 0
    category_count = 0


    def __init__(self, name: str, description: str, products: list[Product]):
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1


    # Работает Задание 2
    def add_product(self, product: Product):
        self.__products.append(product)
        Category.product_count += 1



    @property
    def products(self):
        return "".join(f"{product}\n" for product in self.__products)


    def total_category(self) -> int:
        result = sum([p.quantity for p in self.__products])

        return result


    def __str__(self):

        return f"{self.name}, количество продуктов: {self.total_category()} шт."


class CategoryIterator:




    def __init__(self,category):
        self.__category = category._Category__products
        self.position = 0

    def  __iter__(self):
        return self


    def __next__(self):

        if self.position >= len(self.__category):
            raise StopIteration
        else:
            result = self.__category[self.position]
            self.position += 1
            return result



