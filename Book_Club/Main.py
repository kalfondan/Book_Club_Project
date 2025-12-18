import Utils
import Management

# main function to run the book club program
def main():
    Management.load_data()
    Utils.PrintDefaultMessage()
    while True:
        choice = input("Choose action: ")
        match choice:
            case "1":
                Management.Manage_employees()
            case "2":
                Management.Manage_customers()
            case "3":
                Management.Manage_books()
            case "4":
                Management.Show_all_employees()
            case "5":
                Management.Show_all_customers()
            case "6":
                Management.Show_all_books()
            case "e" | "7":
                Utils.display_message("Exiting the Book Club. Goodbye!")
                break
            case _:
                Utils.display_message("Invalid choice. Please try again.")

        Management.save_data()


if __name__ == "__main__":
    main()
