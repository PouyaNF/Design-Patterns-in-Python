from abc import ABC, abstractmethod

# Product Interface
class Button(ABC):
    @abstractmethod
    def render(self):
        pass

# Concrete Product 1
class WindowsButton(Button):
    def render(self):
        return "Rendering a Windows button"

# Concrete Product 2
class LinuxButton(Button):
    def render(self):
        return "Rendering a Linux button"

# Creator Base Class
class Dialog(ABC):
    @abstractmethod
    def create_button(self):
        pass

    def render_window(self):
        button = self.create_button()
        print(button.render())

# Concrete Creator 1
class WindowsDialog(Dialog):
    def create_button(self):
        return WindowsButton()

# Concrete Creator 2
class LinuxDialog(Dialog):
    def create_button(self):
        return LinuxButton()

# Client Code
dialog = WindowsDialog()
dialog.render_window()  # Rendering a Windows button

dialog = LinuxDialog()
dialog.render_window()  # Rendering a Linux button