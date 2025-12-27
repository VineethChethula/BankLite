from datetime import datetime
from typing import List, Dict, Any

class Account:
    """
    Represents a bank account with basic operations like deposit, withdraw,
    and transaction history.
    """

    def __init__(self, account_id: int, name: str, balance: float = 0.0, transactions: List[str] = None):
        """
        Initialize a new Account instance.

        Args:
            account_id (int): Unique identifier for the account.
            name (str): Name of the account holder.
            balance (float, optional): Initial balance. Defaults to 0.0.
            transactions (List[str], optional): List of past transactions. Defaults to None.
        """
        self.id = account_id
        self.name = name
        self.balance = float(balance)
        self.transactions = transactions if transactions is not None else []

    def deposit(self, amount: float) -> None:
        """
        Deposits a positive amount into the account.

        Args:
            amount (float): The amount to deposit.

        Raises:
            ValueError: If the amount is not positive.
        """
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        
        self.balance += amount
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"[{timestamp}] Deposited: ${amount:.2f}")

    def withdraw(self, amount: float) -> None:
        """
        Withdraws an amount from the account if sufficient funds exist.

        Args:
            amount (float): The amount to withdraw.

        Raises:
            ValueError: If the amount is not positive or funds are insufficient.
        """
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError(f"Insufficient funds. Current balance: ${self.balance:.2f}")

        self.balance -= amount
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.transactions.append(f"[{timestamp}] Withdrew: ${amount:.2f}")

    def get_balance(self) -> float:
        """Returns the current balance."""
        return self.balance

    def get_history(self) -> List[str]:
        """Returns the list of transaction history."""
        return self.transactions

    def to_dict(self) -> Dict[str, Any]:
        """
        Converts the Account object to a dictionary for serialization.

        Returns:
            Dict[str, Any]: Dictionary representation of the account.
        """
        return {
            "id": self.id,
            "name": self.name,
            "balance": self.balance,
            "transactions": self.transactions
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Account':
        """
        Creates an Account object from a dictionary.

        Args:
            data (Dict[str, Any]): Dictionary containing account data.

        Returns:
            Account: Reconstructed Account object.
        """
        return cls(
            account_id=data["id"],
            name=data["name"],
            balance=data["balance"],
            transactions=data.get("transactions", [])
        )
