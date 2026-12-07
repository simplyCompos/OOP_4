class Delivery:
    def __init__(self, order_number):
        self.order_number = order_number

    def calculateCost(self):
        raise NotImplementedError("Метод потрібно перевизначити")


class CourierDelivery(Delivery):
    def __init__(self, order_number, distance):
        super().__init__(order_number)
        self.distance = distance

    def calculateCost(self):
        return 50 + 10 * self.distance

    def getInfo(self):
        return f"Замовлення №{self.order_number} — Кур'єр, {self.distance} км — {self.calculateCost()} грн"


class PickupDelivery(Delivery):
    def calculateCost(self):
        return 0

    def getInfo(self):
        return f"Замовлення №{self.order_number} — Самовивіз — {self.calculateCost()} грн"


# Створення об'єктів
courier = CourierDelivery(42, 3)
pickup = PickupDelivery(43)

# Виведення результатів
print(courier.getInfo())
print(pickup.getInfo())
