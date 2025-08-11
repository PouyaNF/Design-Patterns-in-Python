from abc import ABC, abstractmethod

# Component interface
class Notifier(ABC):
    @abstractmethod
    def send(self, message):
        pass

# Concrete component
class EmailNotifier(Notifier):
    def send(self, message):
        print(f"Sending Email: {message}")

# Base Decorator
class NotifierDecorator(Notifier):
    def __init__(self, wrapped: Notifier):
        self._wrapped = wrapped

    def send(self, message):
        self._wrapped.send(message)

# Concrete decorator 1
class SMSDecorator(NotifierDecorator):
    def send(self, message):
        super().send(message)
        print(f"Sending SMS: {message}")

# Concrete decorator 2
class SlackDecorator(NotifierDecorator):
    def send(self, message):
        super().send(message)
        print(f"Sending Slack message: {message}")

# Client code
email = EmailNotifier()
email_and_sms = SMSDecorator(email)
full_stack = SlackDecorator(email_and_sms)

full_stack.send("Server is down!")
# Output:
# Sending Email: Server is down!
# Sending SMS: Server is down!
# Sending Slack message: Server is down!
