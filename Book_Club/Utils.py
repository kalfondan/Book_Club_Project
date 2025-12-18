# display a message to the user
RED = "\033[31m"
GREEN = "\033[32m"
BLUE = "\033[34m"
RESET = "\033[0m"



def display_message(message):
    print("---------------------------------")
    print(message)
    print("---------------------------------")

def PrintDefaultMessage():
    display_message("\033[0m"+"Welcome to the Book Club!")
    print("1. Managing employee")
    print("2. Managing customers")
    print("3. Managing book")
    print("4. Show all employees")
    print("5. Show all customers")
    print("6. Show all books")
    print("7. Exit")


def PrintDefaultManage_employees():
    display_message(RED+"Managing Employees:")
    print("1. Add employee")
    print("2. Remove employee")
    print("3. Update employee details")
    print("4. Exit")

def PrintDefaultManage_customers():
    display_message(BLUE+ "Managing customers...")
    print("1. add customer")
    print("2. remove customer")
    print("3. update customer details")
    print("4. Exit")


def PrintDefaultManage_Books():
    display_message(GREEN+"Managing books...")
    print("1. add book")
    print("2. remove book")
    print("3. Exit")