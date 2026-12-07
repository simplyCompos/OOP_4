class OrderCalculator:
    def calculateTotal(self, price, quantity):
        if price < 0 or quantity < 0:
            raise ValueError("Помилка вхідних даних")

        return price * quantity
