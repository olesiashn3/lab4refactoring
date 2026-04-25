class Customer:
    def __init__(self, name: str):
        self.name = name


class Dish:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price


class Menu:
    def __init__(self):
        self.dishes = []

    def add_dish(self, dish: Dish):
        self.dishes.append(dish)

    def contains_dish(self, dish: Dish) -> bool:
        return dish in self.dishes