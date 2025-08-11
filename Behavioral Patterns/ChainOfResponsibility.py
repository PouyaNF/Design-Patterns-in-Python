from abc import ABC, abstractmethod

# Handler interface
class Handler(ABC):
    def __init__(self):
        self.next_handler = None

    def set_next(self, handler):
        self.next_handler = handler
        return handler  # allows chaining

    @abstractmethod
    def handle(self, request):
        pass

# Concrete Handlers
class BasicSupport(Handler):
    def handle(self, request):
        if request == "basic":
            print("BasicSupport handled the request.")
        elif self.next_handler:
            self.next_handler.handle(request)
        else:
            print("Request could not be handled.")

class IntermediateSupport(Handler):
    def handle(self, request):
        if request == "intermediate":
            print("IntermediateSupport handled the request.")
        elif self.next_handler:
            self.next_handler.handle(request)
        else:
            print("Request could not be handled.")

class AdvancedSupport(Handler):
    def handle(self, request):
        if request == "advanced":
            print("AdvancedSupport handled the request.")
        elif self.next_handler:
            self.next_handler.handle(request)
        else:
            print("Request could not be handled.")

# Client code
basic = BasicSupport()
intermediate = IntermediateSupport()
advanced = AdvancedSupport()

basic.set_next(intermediate).set_next(advanced)

basic.handle("intermediate")  # Output: IntermediateSupport handled the request.
basic.handle("advanced")      # Output: AdvancedSupport handled the request.
basic.handle("unknown")       # Output: Request could not be handled.