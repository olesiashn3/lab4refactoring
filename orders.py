from abc import ABC, abstractmethod
from typing import List
from models import Customer, Dish


class Order(ABC):
    def __init__(self, order_id: int, customer: Customer, dishes: List[Dish]):
        self.order_id = order_id
        self.customer = customer
        self.dishes = dishes

    @abstractmethod
    def get_type(self) -> str:
        pass


class RegularOrder(Order):
    def get_type(self) -> str:
        return "Regular"


class BulkOrder(Order):
    def get_type(self) -> str:
        return "Bulk"


class OrderFactory:
    _id_counter = 1

    @classmethod
    def create_order(cls, order_type: str, customer: Customer, dishes: List[Dish]) -> Order:
        if not customer:
            raise ValueError("Customer is required to create an order.")

        order_id = cls._id_counter
        cls._id_counter += 1

        if order_type.lower() == "bulk":
            return BulkOrder(order_id, customer, dishes)
        return RegularOrder(order_id, customer, dishes)


class OrderDatabase:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(OrderDatabase, cls).__new__(cls)
            cls._instance.orders = []
        return cls._instance

    def save_order(self, order: Order):
        self.orders.append(order)