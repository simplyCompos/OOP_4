class Notifier:
    def send(self, message):
        raise NotImplementedError


class ConsoleNotifier(Notifier):
    def send(self, message):
        print(f"ConsoleNotifier: {message}")


class LogNotifier(Notifier):
    def __init__(self):
        self.messages = []

    def send(self, message):
        self.messages.append(message)
        print(f"LogNotifier: записано «{message}»")


class OrderService:
    def __init__(self, notifier):
        self.notifier = notifier

    def place_order(self, order_id):
        print(f"Замовлення №{order_id} оформлено.")
        message = f"Замовлення №{order_id} підтверджено."
        self.notifier.send(message)


# Перший варіант — сповіщення в консолі
console_notifier = ConsoleNotifier()
order_service1 = OrderService(console_notifier)

order_service1.place_order(42)

print()

# Другий варіант — збереження повідомлень у списку
log_notifier = LogNotifier()
order_service2 = OrderService(log_notifier)

order_service2.place_order(43)

print()
print("Збережені повідомлення:")
for message in log_notifier.messages:
    print(message)
