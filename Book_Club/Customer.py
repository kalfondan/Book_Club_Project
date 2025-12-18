class Customer:
    def __init__(self, name, id, phone, email):
        self.name = name
        self.id = id
        self.phone = phone
        self.email = email
        self.books_read = []

    def add_book(self, book_title:str):
        self.books_read.append(book_title)

    def get_books_read(self):
        return self.books_read

    def price_discount(self, book_price :int) -> int:
        if len(self.books_read) >= 5:
            return book_price * 0.8  # Apply 20% discount
        elif len(self.books_read) >= 10:
            return book_price * 0.5  # Apply 50% discount
        elif len(self.books_read) == 0:
            return book_price  # Apply 0% discount
        return book_price

    def search_book(self, book_title: str) -> bool:
        return book_title in self.books_read
    
    def update_details(self, name: str, phone: str, email: str):
        self.name = name
        self.phone = phone
        self.email = email

    def __str__(self):
        return f"Member Name: {self.name}, Email: {self.email}, Books Read: {', '.join(self.books_read)}"
    
    def __repr__(self):
        return f"Member({self.name},{self.id},{self.phone} {self.email}, {self.books_read})"
    

    def to_dict(self):
        return {
            "name": self.name,
            "id": self.id,
            "phone": self.phone,
            "email": self.email,
            "books_read": self.books_read
        }
        
    @classmethod
    def from_dict(cls, data: dict):
        cust = cls(
            name=data["name"],
            id=data["id"],
            phone=data["phone"],
            email=data["email"]
        )
        cust.books_read = data.get("books_read", [])
        return cust
