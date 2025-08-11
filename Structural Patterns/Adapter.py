# Existing class with an incompatible interface
class OldPrinter:
    def print_text(self, message):
        return f"OldPrinter: {message}"

# Target interface expected by the client
class NewPrinterInterface:
    def display(self, message):
        pass

# Adapter class that makes OldPrinter compatible with NewPrinterInterface
class PrinterAdapter(NewPrinterInterface):
    def __init__(self, old_printer):
        self.old_printer = old_printer

    def display(self, message):
        return self.old_printer.print_text(message)

# Client code that expects NewPrinterInterface
def client_code(printer: NewPrinterInterface):
    output = printer.display("Hello, world!")
    print(output)

# Using the adapter
old_printer = OldPrinter()
adapter = PrinterAdapter(old_printer)

client_code(adapter)
# Output: OldPrinter: Hello, world!
