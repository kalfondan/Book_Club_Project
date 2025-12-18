import unittest
from Book_Club.Customer import Customer  # נניח ששמרת את המחלקה בקובץ customer.py

class TestCustomer(unittest.TestCase):

    def setUp(self):
        self.cust = Customer(name="Dan", id=1, phone="0501234567", email="dan@example.com")

    def test_customer_initialization(self):
        self.assertEqual(self.cust.name, "Dan")
        self.assertEqual(self.cust.id, 1)
        self.assertEqual(self.cust.phone, "0501234567")
        self.assertEqual(self.cust.email, "dan@example.com")
        self.assertEqual(self.cust.books_read, [])

    def test_add_book(self):
        self.cust.add_book("Python 101")
        self.assertIn("Python 101", self.cust.books_read)

    def test_price_discount(self):
        self.assertEqual(self.cust.price_discount(100), 100)

        for i in range(5):
            self.cust.add_book(f"Book{i}")
        self.assertEqual(self.cust.price_discount(100), 80)

        for i in range(5, 10):
            self.cust.add_book(f"Book{i}")
        self.assertEqual(self.cust.price_discount(100), 50)

    def test_search_book(self):
        self.cust.add_book("Python 101")
        self.assertTrue(self.cust.search_book("Python 101"))
        self.assertFalse(self.cust.search_book("Java 101"))

    def test_update_details(self):
        self.cust.update_details("David", "0529876543", "david@example.com")
        self.assertEqual(self.cust.name, "David")
        self.assertEqual(self.cust.phone, "0529876543")
        self.assertEqual(self.cust.email, "david@example.com")

    def test_to_from_dict(self):
        self.cust.add_book("Python 101")
        data = self.cust.to_dict()
        new_cust = Customer.from_dict(data)
        self.assertEqual(new_cust.name, self.cust.name)
        self.assertEqual(new_cust.books_read, self.cust.books_read)

    def test_str_repr(self):
        self.cust.add_book("Python 101")
        self.assertIn("Dan", str(self.cust))
        self.assertIn("Python 101", str(self.cust))
        self.assertIn("Dan", repr(self.cust))
        self.assertIn("Python 101", repr(self.cust))

if __name__ == '__main__':
    unittest.main()
