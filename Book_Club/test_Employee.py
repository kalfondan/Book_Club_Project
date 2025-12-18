import unittest
from Book_Club.Employee import Employee  # נניח ששמרת את המחלקה בקובץ employee.py

class TestEmployee(unittest.TestCase):

    def setUp(self):
        self.emp_regular = Employee("Dan", 1, "0501234567", "dan@example.com", "Regular", 9, 17)
        self.emp_manager = Employee("Alice", 2, "0507654321", "alice@example.com", "Manager", 8, 16)
        self.emp_intern = Employee("Bob", 3, "0501112222", "bob@example.com", "Intern", 10, 14)

    def test_employee_initialization(self):
        self.assertEqual(self.emp_regular.name, "Dan")
        self.assertEqual(self.emp_regular.id, 1)
        self.assertEqual(self.emp_regular.phone, "0501234567")
        self.assertEqual(self.emp_regular.email, "dan@example.com")
        self.assertEqual(self.emp_regular.employee_type, "Regular")
        self.assertEqual(self.emp_regular.start_of_work, 9)
        self.assertEqual(self.emp_regular.end_of_work, 17)
        self.assertEqual(self.emp_regular.Payslip, [])

    def test_add_payslip(self):
        # Regular
        self.emp_regular.add_payslip(1000)
        self.assertEqual(self.emp_regular.Payslip[0], 1000)

        # Manager
        self.emp_manager.add_payslip(1000)
        self.assertEqual(self.emp_manager.Payslip[0], 1200)  # 20% יותר

        # Intern
        self.emp_intern.add_payslip(1000)
        self.assertEqual(self.emp_intern.Payslip[0], 800)   # 20% פחות

    def test_get_SumPayslip(self):
        self.emp_regular.add_payslip(1000)
        self.emp_regular.add_payslip(2000)
        self.assertEqual(self.emp_regular.get_SumPayslip(), 3000)

        self.emp_manager.add_payslip(1000)
        self.emp_manager.add_payslip(500)
        self.assertEqual(self.emp_manager.get_SumPayslip(), 1800)  # 1200 + 600

    def test_to_from_dict(self):
        self.emp_regular.add_payslip(1000)
        data = self.emp_regular.to_dict()
        new_emp = Employee.from_dict(data)
        self.assertEqual(new_emp.name, self.emp_regular.name)
        self.assertEqual(new_emp.Payslip, self.emp_regular.Payslip)
        self.assertEqual(new_emp.employee_type, self.emp_regular.employee_type)

    def test_str_repr(self):
        self.assertIn("Dan", str(self.emp_regular))
        self.assertIn("9 - 17", str(self.emp_regular))
        self.assertIn("Dan", repr(self.emp_regular))
        self.assertIn("9 - 17", repr(self.emp_regular))

if __name__ == '__main__':
    unittest.main()
