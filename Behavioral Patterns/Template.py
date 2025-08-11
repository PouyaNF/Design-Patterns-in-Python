from abc import ABC, abstractmethod

# Abstract base class
class DocumentGenerator(ABC):
    def generate_document(self):
        self.open_file()
        self.write_content()
        self.save_file()

    def open_file(self):
        print("Opening file...")

    @abstractmethod
    def write_content(self):
        pass

    def save_file(self):
        print("Saving file...")

# Concrete subclass 1
class PDFGenerator(DocumentGenerator):
    def write_content(self):
        print("Writing PDF content...")

# Concrete subclass 2
class WordGenerator(DocumentGenerator):
    def write_content(self):
        print("Writing Word content...")

# Client code
pdf = PDFGenerator()
pdf.generate_document()

word = WordGenerator()
word.generate_document()

# Output:
# Opening file...
# Writing PDF content...
# Saving file...
# Opening file...
# Writing Word content...
# Saving file...
