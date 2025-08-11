from abc import ABC, abstractmethod

# Mediator Interface
class Mediator(ABC):
    @abstractmethod
    def send(self, message, sender):
        pass

# Concrete Mediator
class ChatRoom(Mediator):
    def __init__(self):
        self.users = []

    def register(self, user):
        self.users.append(user)
        user.mediator = self

    def send(self, message, sender):
        for user in self.users:
            if user != sender:
                user.receive(message, sender)

# Colleague
class User:
    def __init__(self, name):
        self.name = name
        self.mediator = None

    def send(self, message):
        print(f"{self.name} sends: {message}")
        self.mediator.send(message, self)

    def receive(self, message, sender):
        print(f"{self.name} receives from {sender.name}: {message}")

# Client code
chat_room = ChatRoom()

alice = User("Alice")
bob = User("Bob")
carol = User("Carol")

chat_room.register(alice)
chat_room.register(bob)
chat_room.register(carol)

alice.send("Hi everyone!")
bob.send("Hello Alice!")
