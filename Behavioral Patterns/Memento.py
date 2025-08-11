# Memento: Stores the state
class Memento:
    def __init__(self, state):
        self._state = state

    def get_saved_state(self):
        return self._state

# Originator: Has state and creates/restores mementos
class TextEditor:
    def __init__(self):
        self._content = ""

    def write(self, text):
        self._content += text

    def save(self):
        return Memento(self._content)

    def restore(self, memento):
        self._content = memento.get_saved_state()

    def get_content(self):
        return self._content

# Caretaker: Manages saved states
class History:
    def __init__(self):
        self._mementos = []

    def push(self, memento):
        self._mementos.append(memento)

    def pop(self):
        return self._mementos.pop()

# Usage
editor = TextEditor()
history = History()

editor.write("Hello, ")
history.push(editor.save())  # Save state 1

editor.write("world!")
history.push(editor.save())  # Save state 2

editor.write(" This should be undone.")

print("Current:", editor.get_content())  
# Output: Current: Hello, world! This should be undone.

editor.restore(history.pop())  # Undo last
print("After 1 undo:", editor.get_content())  
# Output: After 1 undo: Hello, world!

editor.restore(history.pop())  # Undo again
print("After 2 undos:", editor.get_content())  
# Output: After 2 undos: Hello, 