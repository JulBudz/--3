class Taggable:
    def tag(self):
        raise NotImplementedError()


class Book(Taggable):
    def __init__(self, author, title):
        if title == "":
            raise ValueError("Название книги не может быть пустым")

        self.author = author
        self.title = title
        self.code = None

    def tag(self):
        words = self.title.split()
        return [word for word in words if word[0].isupper()]

    def __str__(self):
        parts = self.author.split()

        short_name = ""

        if len(parts) >= 2:
            short_name = f"{parts[0][0]}.{parts[1]}"
        else:
            short_name = self.author

        return f"[{self.code}] {short_name} '{self.title}'"


class Library:
    book_id = 1

    def __init__(self, number, address):
        self.number = number
        self.address = address
        self.books = []

    def __iadd__(self, book):
        book.code = Library.book_id
        Library.book_id += 1

        self.books.append(book)
        return self

    def __iter__(self):
        return iter(self.books)


lib = Library(1, '51 Some str., NY')

lib += Book('Leo Tolstoi', 'War and Peace')
lib += Book('Charles Dickens', 'David Copperfield')

for book in lib:
    print(book)
    print(book.tag())