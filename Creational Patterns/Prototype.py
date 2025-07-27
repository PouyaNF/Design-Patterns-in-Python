from abc import ABC, abstractmethod
import copy

# Prototype Interface
class Prototype(ABC):
    @abstractmethod
    def clone(self):
        pass

# Concrete Prototype
class Document(Prototype):
    def __init__(self, title, content, metadata):
        self.title = title
        self.content = content
        self.metadata = metadata

    def __str__(self):
        return f"Title: {self.title}, Content: {self.content}, Metadata: {self.metadata}"

    def clone(self):
        # Deep copy to avoid shared references
        return copy.deepcopy(self)

# Client Code
original = Document("Report", "This is the content.", {"author": "Alice", "version": 1})

# Clone the original
clone1 = original.clone()
clone1.metadata["version"] = 2

clone2 = original.clone()
clone2.metadata["author"] = "Bob"

print("Original:", original)
# Output: Original: Title: Report, Content: This is the content., Metadata: {'author': 'Alice', 'version': 1}

print("Clone 1:", clone1)
# Output: Clone 1: Title: Report, Content: This is the content., Metadata: {'author': 'Alice', 'version': 2}

print("Clone 2:", clone2)
# Output: Clone 2: Title: Report, Content: This is the content., Metadata: {'author': 'Bob', 'version': 1}
