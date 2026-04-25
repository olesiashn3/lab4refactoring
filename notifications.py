from abc import ABC, abstractmethod
from typing import List
from orders import Order


class OrderObserver(ABC):
    @abstractmethod
    def update(self, order: Order):
        pass


class Kitchen(OrderObserver):
    def __init__(self):
        self.received_orders = []

    def update(self, order: Order):
        self.received_orders.append(order)


class KitchenNotifier:
    def __init__(self):
        self._observers: List[OrderObserver] = []

    def attach(self, observer: OrderObserver):
        self._observers.append(observer)

    def notify(self, order: Order):
        for observer in self._observers:
            observer.update(order)