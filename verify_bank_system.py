import os
import unittest
from account import Account
from bank import Bank

class TestBankLite(unittest.TestCase):
    
    def setUp(self):
        """Set up a fresh bank for each test."""
        self.bank = Bank()
        # Clean up any existing test file
        if os.path.exists("test_bank.json"):
            os.remove("test_bank.json")

    def tearDown(self):
        """Clean up after tests."""
        if os.path.exists("test_bank.json"):
            os.remove("test_bank.json")

    def test_account_creation(self):
        acc = self.bank.create_account("Test User", 100.0)
        self.assertEqual(acc.name, "Test User")
        self.assertEqual(acc.get_balance(), 100.0)
        self.assertEqual(acc.id, 1)

    def test_deposit_withdraw(self):
        acc = self.bank.create_account("Alice", 500.0)
        acc.deposit(200.0)
        self.assertEqual(acc.get_balance(), 700.0)
        
        acc.withdraw(100.0)
        self.assertEqual(acc.get_balance(), 600.0)
        
        # Test history
        history = acc.get_history()
        self.assertEqual(len(history), 3) # Initial + Deposit + Withdraw (Assuming init deposit is NOT a transaction unless explicitly coded??) 
        # Wait, looking at code:
        # Bank.create_account -> calls new_account.deposit(initial_deposit).
        # Account.deposit -> adds to history
        # So yes, initial deposit is 1 transaction.
        # Then we did deposit(200) -> 2nd transaction.
        # Then withdraw(100) -> 3rd transaction.
        
    def test_insufficient_funds(self):
        acc = self.bank.create_account("Bob", 50.0)
        with self.assertRaises(ValueError):
            acc.withdraw(100.0)

    def test_bank_operations(self):
        """Test the Bank class wrapper methods."""
        acc = self.bank.create_account("Charlie", 500.0)
        
        self.bank.deposit_to_account(acc.id, 200.0)
        self.assertEqual(acc.get_balance(), 700.0)
        
        self.bank.withdraw_from_account(acc.id, 100.0)
        self.assertEqual(acc.get_balance(), 600.0)
        
        # Test insufficient funds via Bank
        with self.assertRaises(ValueError):
            self.bank.withdraw_from_account(acc.id, 1000.0)
            
        # Test invalid account ID
        with self.assertRaises(ValueError):
            self.bank.deposit_to_account(999, 100.0)

    def test_persistence(self):
        # Create data
        acc1 = self.bank.create_account("User1", 1000)
        self.bank.save_to_file("test_bank.json")
        
        # Reload data
        new_bank = Bank()
        new_bank.load_from_file("test_bank.json")
        
        loaded_acc = new_bank.find_account_by_id(acc1.id)
        self.assertIsNotNone(loaded_acc)
        self.assertEqual(loaded_acc.name, "User1")
        self.assertEqual(loaded_acc.get_balance(), 1000)

if __name__ == "__main__":
    unittest.main()
