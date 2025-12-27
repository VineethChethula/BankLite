import json
import os
from typing import Optional, List
from account import Account

class Bank:
    """
    Manages a collection of Account objects and handles persistence.
    """

    def __init__(self):
        """Initialize the Bank with an empty list of accounts."""
        self.accounts: List[Account] = []

    def create_account(self, name: str, initial_deposit: float) -> Account:
        """
        Creates a new account with a unique ID and initial deposit.

        Args:
            name (str): The name of the account holder.
            initial_deposit (float): The initial amount to deposit.

        Returns:
            Account: The newly created Account object.
        """
        # Generate a new ID based on the highest existing ID + 1, or 1 if empty
        new_id = 1
        if self.accounts:
            new_id = max(acc.id for acc in self.accounts) + 1
        
        new_account = Account(account_id=new_id, name=name)
        if initial_deposit > 0:
            new_account.deposit(initial_deposit)
        
        self.accounts.append(new_account)
        return new_account

    def find_account_by_id(self, account_id: int) -> Optional[Account]:
        """
        Finds an account by its unique ID.

        Args:
            account_id (int): The ID to search for.

        Returns:
            Optional[Account]: The Account object if found, else None.
        """
        for account in self.accounts:
            if account.id == account_id:
                return account
        return None

    def save_to_file(self, filename: str = "bank.json") -> None:
        """
        Saves all accounts to a JSON file.

        Args:
            filename (str): The name of the file to save to.
        """
        data = [account.to_dict() for account in self.accounts]
        try:
            with open(filename, 'w') as f:
                json.dump(data, f, indent=4)
        except IOError as e:
            print(f"Error saving to file: {e}")

    def load_from_file(self, filename: str = "bank.json") -> None:
        """
        Loads accounts from a JSON file. Handles cases where file doesn't exist
        or is corrupt.

        Args:
            filename (str): The name of the file to load from.
        """
        if not os.path.exists(filename):
            return  # Start fresh if file doesn't exist

        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                self.accounts = [Account.from_dict(item) for item in data]
        except (IOError, json.JSONDecodeError) as e:
            print(f"Error loading from file: {e}. Starting with empty bank.")
            self.accounts = []

    def deposit_to_account(self, account_id: int, amount: float) -> None:
        """
        Deposits an amount to a specific account.

        Args:
            account_id (int): The ID of the account.
            amount (float): The amount to deposit.
        
        Raises:
            ValueError: If account not found or amount invalid.
        """
        account = self.find_account_by_id(account_id)
        if not account:
            raise ValueError("Account not found.")
        account.deposit(amount)

    def withdraw_from_account(self, account_id: int, amount: float) -> None:
        """
        Withdraws an amount from a specific account.

        Args:
            account_id (int): The ID of the account.
            amount (float): The amount to withdraw.

        Raises:
            ValueError: If account not found, amount invalid, or insufficient funds.
        """
        account = self.find_account_by_id(account_id)
        if not account:
            raise ValueError("Account not found.")
        account.withdraw(amount)

    def show_account_details(self, account_id: int) -> None:
        """
        Prints details of a specific account.

        Args:
            account_id (int): The ID of the account.
        """
        account = self.find_account_by_id(account_id)
        if not account:
            print("Account not found.")
            return
        
        print(f"\n--- Account Details ---")
        print(f"ID: {account.id}")
        print(f"Name: {account.name}")
        print(f"Balance: ${account.balance:.2f}")
