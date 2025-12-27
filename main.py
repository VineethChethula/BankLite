import sys
from bank import Bank

def get_valid_float(prompt: str) -> float:
    """Constantly prompt user until a valid positive float is entered."""
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Amount must be positive.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_valid_int(prompt: str) -> int:
    """Constantly prompt user until a valid integer is entered."""
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Invalid input. Please enter an integer.")

def account_menu(bank: Bank, account_id: int):
    """
    Menu for logged-in users to perform operations on their account.
    """
    account = bank.find_account_by_id(account_id)
    if not account:
        print("Account not found.")
        return

    while True:
        print(f"\n--- Account Menu: {account.name} (ID: {account.id}) ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. View History")
        print("5. Logout")

        choice = input("Enter your choice: ")

        if choice == '1':
            amount = get_valid_float("Enter amount to deposit: ")
            try:
                bank.deposit_to_account(account.id, amount)
                print(f"Successfully deposited ${amount:.2f}. New balance: ${account.get_balance():.2f}")
                bank.save_to_file()
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == '2':
            amount = get_valid_float("Enter amount to withdraw: ")
            try:
                bank.withdraw_from_account(account.id, amount)
                print(f"Successfully withdrew ${amount:.2f}. New balance: ${account.get_balance():.2f}")
                bank.save_to_file()
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == '3':
            bank.show_account_details(account.id)

        elif choice == '4':
            print("\n--- Transaction History ---")
            history = account.get_history()
            if not history:
                print("No transactions yet.")
            else:
                for entry in history:
                    print(entry)

        elif choice == '5':
            print("Logging out...")
            break
        
        else:
            print("Invalid choice. Please try again.")

def main_menu():
    """
    Main entry point for the application.
    """
    bank = Bank()
    bank.load_from_file()
    
    print("Welcome to BankLite System!")

    while True:
        print("\n--- Main Menu ---")
        print("1. Create New Account")
        print("2. Login to Account")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter your name: ").strip()
            if not name:
                print("Name cannot be empty.")
                continue
            
            initial_deposit = get_valid_float("Enter initial deposit amount: ")
            
            new_account = bank.create_account(name, initial_deposit)
            bank.save_to_file()
            print(f"\nAccount created successfully!")
            print(f"Your Account ID is: {new_account.id}")
            print(f"Please remember this ID to login.")

        elif choice == '2':
            account_id = get_valid_int("Enter your Account ID: ")
            account = bank.find_account_by_id(account_id)
            if account:
                account_menu(bank, account.id)
            else:
                print("Account ID not found. Please try again.")

        elif choice == '3':
            print("Saving data...")
            bank.save_to_file()
            print("Thank you for using BankLite. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\nExiting program gracefully...")
        sys.exit(0)
