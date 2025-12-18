import Utils
import Customer
from Customer import Customer
from Employee import Employee
import json


all_customers = []
all_employee = []
all_books = []


def employee_exists(id):
    for emp in all_employee:
        if emp.id == id:
            return True
    return False

def customer_exists(id):
    for cust in all_customers:
        if cust.id == id:
            return True
    return False

def Manage_employees():
    #load data?
    while True:
        Utils.PrintDefaultManage_employees()
        choice = input("Choose action: ")
        match choice:
            case "1":
                print("Enter new employee details:")
                name = input("Name: ")
                id = input("ID/Employee code: ")
                phone = input("Phone: ")
                email = input("Email: ")
                employee_type = input("Employee type (Manager/Cashier/Sales, etc.): ")
                start_of_work = input("Start time (e.g. 09:00): ")
                end_of_work = input("End time (e.g. 17:00): ")
                if not employee_exists(id):
                    new_employee = Employee(name, id, phone, email, employee_type, start_of_work, end_of_work)
                    print(f"\Employee{name} created successfully!\n")
                    all_employee.append(new_employee)
                else:
                    Utils.display_message("Employee with this ID already exists.")
            case "2":
                emp_id = input("Enter the Employee ID to remove: ")
                for emp in all_employee:
                    if emp.id == emp_id:
                        all_employee.remove(emp)
                        print(f"Employee with ID {emp_id} has been removed.\n")
                        break
                else:
                    Utils.display_message("Employee with this ID does not exist.")
            case "3":
                emp_id = input("Enter the Employee ID to update payslip: ")
                for emp in all_employee:
                    if emp.id == emp_id:
                        try:
                            payslip_amount = float(input("Enter the payslip amount: "))
                            emp.add_payslip(payslip_amount)
                            print(f"Payslip updated for Employee ID {emp_id}.\n")
                        except ValueError:
                            Utils.display_message("Invalid amount. Please enter a numeric value.")
                        break
            case "e" | "4":
                Utils.display_message("Exiting Managing employees. Goodbye!")
                Utils.PrintDefaultMessage()
                break
            case _:
                Utils.display_message("Invalid choice. Please try again.")

def Manage_customers():
          
             while True:
                    Utils.PrintDefaultManage_customers()
                    choice = input("Choose action: ")
                    match choice:
                        case "1":
                            print("Enter new customer details:")
                            name = input("Name: ")
                            id = input("ID/Customer code: ")
                            phone = input("Phone: ")
                            email = input("Email: ")
                            if not customer_exists(id):
                                new_customer = Customer.Customer(name, id, phone, email)
                                print(f"\nCustomer {name} created successfully!\n")
                                all_customers.append(new_customer)
                            else:
                                Utils.display_message("Customer with this ID already exists.")
                        case "2":
                            cust_id = input("Enter the Customer ID to remove: ")        
                            for cust in all_customers:
                                if cust.id == cust_id:
                                    all_customers.remove(cust)
                                    print(f"Customer with ID {cust_id} has been removed.\n")
                                    break
                            else:
                                Utils.display_message("Customer with this ID does not exist.")
                        case "3":
                            cust_id = input("Enter the Customer ID to update details: ")
                            for cust in all_customers:
                              
                                if cust.id == cust_id:
                                    print("Enter updated customer details:")
                                    name = input("Name: ")
                                    phone = input("Phone: ")
                                    email = input("Email: ")
                                    cust.update_details(name, phone, email)
                                    
                                  #  cust.books_read = []  # Reset books read on detail update
                                    print(f"Customer details updated for Customer ID {cust_id}.\n")
                                    break
                            else:
                                Utils.display_message("Customer with this ID does not exist.")
                        case "e" | "4":
                            Utils.display_message("Exiting Managing customers. Goodbye!")
                            Utils.PrintDefaultMessage()
                            break
                        case _:
                            Utils.display_message("Invalid choice. Please try again.")

def Manage_books():

    while True:
        Utils.PrintDefaultManage_Books()
        choice = input("Choose action: ")
        match choice:
            case "1":
                book_title = input("Enter the book title to add: ")
                if book_title not in all_books:
                    all_books.append(book_title)
                    print(f"Book '{book_title}' added successfully!\n")
                else:
                    Utils.display_message("This book already exists in the collection.")
            case "2":
                book_title = input("Enter the book title to remove: ")
                if book_title in all_books:
                    all_books.remove(book_title)
                    print(f"Book '{book_title}' removed successfully!\n")
                else:
                    Utils.display_message("This book does not exist in the collection.")
            case "e" | "3":
                Utils.display_message("Exiting Managing books. Goodbye!")
                Utils.PrintDefaultMessage()
                break
            case _:
                Utils.display_message("Invalid choice. Please try again.")

def Show_all_employees():
    for emp in all_employee:
        print(emp)

def Show_all_customers():
    for cust in all_customers:
        print(cust)

def Show_all_books():
    for book in all_books:
        print(book)

def save_data():
    data = {
        "employees": [emp.to_dict() for emp in all_employee],
        "customers": [cust.to_dict() for cust in all_customers],
        "books": all_books
    }
    with open(r"C:\Users\Dan\source\PyDanka\Book_Club_Project\Data\book_club_data.json", "w") as f:
        json.dump(data, f)

def load_data():
    global all_employee, all_customers, all_books
    try:
        with open(r"C:\Users\Dan\source\PyDanka\Book_Club_Project\Data\book_club_data.json", "r") as f:
            data = json.load(f)
            all_employee = [Employee.from_dict(emp_data) for emp_data in data.get("employees", [])]
            all_customers = [Customer.from_dict(cust_data) for cust_data in data.get("customers", [])]
            all_books = data.get("books", [])
    except FileNotFoundError:
        Utils.display_message("Data file not found. Starting with empty data.")