from abc import ABC, abstractmethod

# Strategy Interface
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

# Concrete Strategies
class CreditCardPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid {amount} using Credit Card.")

class PayPalPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid {amount} using PayPal.")

class BitcoinPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid {amount} using Bitcoin.")

# Context
class ShoppingCart:
    def __init__(self):
        self.strategy = None

    def set_payment_strategy(self, strategy):
        self.strategy = strategy

    def checkout(self, amount):
        if self.strategy:
            self.strategy.pay(amount)
        else:
            print("Payment strategy not set!")

# Client code
cart = ShoppingCart()
cart.set_payment_strategy(PayPalPayment())
cart.checkout(50)

cart.set_payment_strategy(BitcoinPayment())
cart.checkout(100)

# Output:
# Paid 50 using PayPal.
# Paid 100 using Bitcoin.
