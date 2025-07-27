from abc import ABC, abstractmethod

# Abstract Product A
class Button(ABC):
    @abstractmethod
    def render(self):
        pass

# Abstract Product B
class Checkbox(ABC):
    @abstractmethod
    def render(self):
        pass

# Concrete Product A1
class WindowsButton(Button):
    def render(self):
        return "Windows Button"

# Concrete Product B1
class WindowsCheckbox(Checkbox):
    def render(self):
        return "Windows Checkbox"

# Concrete Product A2
class LinuxButton(Button):
    def render(self):
        return "Linux Button"

# Concrete Product B2
class LinuxCheckbox(Checkbox):
    def render(self):
        return "Linux Checkbox"

# Abstract Factory
class GUIFactory(ABC):
    @abstractmethod
    def create_button(self):
        pass

    @abstractmethod
    def create_checkbox(self):
        pass

# Concrete Factory 1
class WindowsFactory(GUIFactory):
    def create_button(self):
        return WindowsButton()

    def create_checkbox(self):
        return WindowsCheckbox()

# Concrete Factory 2
class LinuxFactory(GUIFactory):
    def create_button(self):
        return LinuxButton()

    def create_checkbox(self):
        return LinuxCheckbox()

# Client Code
def render_ui(factory: GUIFactory):
    button = factory.create_button()
    checkbox = factory.create_checkbox()
    print(button.render())
    print(checkbox.render())

render_ui(WindowsFactory())
# Output:
# Windows Button
# Windows Checkbox

render_ui(LinuxFactory())
# Output:
# Linux Button
# Linux Checkbox
