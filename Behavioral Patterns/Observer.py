from abc import ABC, abstractmethod

# Abstract Observer
class Observer(ABC):
    @abstractmethod
    def update(self, message):
        pass

# Concrete observers
class EmailSubscriber(Observer):
    def update(self, message):
        print(f"Email Subscriber received: {message}")

class SMSSubscriber(Observer):
    def update(self, message):
        print(f"SMS Subscriber received: {message}")

# Subject (Publisher)
class NewsPublisher:
    def __init__(self):
        self.subscribers = []

    def subscribe(self, observer):
        self.subscribers.append(observer)

    def unsubscribe(self, observer):
        self.subscribers.remove(observer)

    def notify(self, message):
        for subscriber in self.subscribers:
            subscriber.update(message)

# Client code
publisher = NewsPublisher()

email_user = EmailSubscriber()
sms_user = SMSSubscriber()

publisher.subscribe(email_user)
publisher.subscribe(sms_user)

publisher.notify("Breaking News: Observer Pattern with ABCs!")

# Output:
# Email Subscriber received: Breaking News: Observer Pattern with ABCs!
# SMS Subscriber received: Breaking News: Observer Pattern with ABCs!
