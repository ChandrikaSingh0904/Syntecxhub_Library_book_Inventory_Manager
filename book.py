class Book:
    def __init__(self, title, author, issued=False):
        self.title = title
        self.author = author
        self.issued = issued

    def to_dict(self):
        """Convert the Book object to a dictionary for JSON conversion."""
        return {
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Book instance from a dictionary loaded from JSON."""
        return cls(
            title=data.get("title"),
            author=data.get("author"),
            issued=data.get("issued", False)
        )