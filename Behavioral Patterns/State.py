from abc import ABC, abstractmethod

# State Interface
class State(ABC):
    @abstractmethod
    def publish(self, context):
        pass

# Concrete States
class Draft(State):
    def publish(self, context):
        print("Moving from Draft to Moderation")
        context.set_state(Moderation())

class Moderation(State):
    def publish(self, context):
        print("Approving... Moving from Moderation to Published")
        context.set_state(Published())

class Published(State):
    def publish(self, context):
        print("Already Published. No state change.")

# Context
class Document:
    def __init__(self):
        self._state = Draft()

    def set_state(self, state):
        self._state = state

    def publish(self):
        self._state.publish(self)

# Client
doc = Document()
doc.publish()  # Output: Moving from Draft to Moderation
doc.publish()  # Output: Approving... Moving from Moderation to Published
doc.publish()  # Output: Already Published. No state change.