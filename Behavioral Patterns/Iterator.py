# Custom collection and iterator
class BookCollection:
    def __init__(self):
        self.books = []

    def add_book(self, title):
        self.books.append(title)

    def __iter__(self):
        return BookIterator(self.books)

class BookIterator:
    def __init__(self, books):
        self._books = books
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index < len(self._books):
            book = self._books[self._index]
            self._index += 1
            return book
        else:
            raise StopIteration

# Client code
collection = BookCollection()
collection.add_book("1984")
collection.add_book("Brave New World")
collection.add_book("Fahrenheit 451")

for book in collection:
    print(book)

# Output:
# 1984
# Brave New World
# Fahrenheit 451