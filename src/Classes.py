


class Product:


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



class Category:
    
    product_count = 0

    def __init__(self, name: str, description: str, products: list[Product]):
        self.name = name
        self.description = description
        self.__products = products


    # Работает Задание 2
    def add_product(self, product: Product):
        self.__products.append(product)
        Category.product_count += 1



    @property
    def products(self):
        result = ""
        for product in self.__products:
            note = f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"
            result += note
        return result


    def category_count(self) -> int:
        result = sum([p.quantity for p in self.__products])

        return result
