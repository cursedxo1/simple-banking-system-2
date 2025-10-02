
import datetime
from typing import Dict, Optional


class Account:
    """Represents a bank account with basic banking operations."""
    
    def __init__(self, account_number: str, account_holder: str, initial_balance: float = 0.0):
        """
        Initialize a new bank account.
        
        Args:
            account_number (str): Unique account identifier
            account_holder (str): Name of the account holder
            initial_balance (float): Starting balance (default: 0.0)
        """
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = initial_balance
        self.created_date = datetime.datetime.now()
        self.transaction_history = []
        
        # Record initial deposit if any
        if initial_balance > 0:
            self._add_transaction("Initial Deposit", initial_balance)
    
    def deposit(self, amount: float) -> bool:
        """
        Deposit money into the account.
        
        Args:
            amount (float): Amount to deposit
            
        Returns:
            bool: True if successful, False otherwise
        """
        if amount <= 0:
            print(" Error: Deposit amount must be positive!")
            return False
        
        self.balance += amount
        self._add_transaction("Deposit", amount)
        print(f" Successfully deposited ${amount:.2f}")
        print(f" New balance: ${self.balance:.2f}")
        return True
    
    def withdraw(self, amount: float) -> bool:
        """
        Withdraw money from the account.
        
        Args:
            amount (float): Amount to withdraw
            
        Returns:
            bool: True if successful, False otherwise
        """
        if amount <= 0:
            print(" Error: Withdrawal amount must be positive!")
            return False
        
        if amount > self.balance:
            print(f" Error: Insufficient funds! Available balance: ${self.balance:.2f}")
            return False
        
        self.balance -= amount
        self._add_transaction("Withdrawal", -amount)
        print(f" Successfully withdrew ${amount:.2f}")
        print(f" New balance: ${self.balance:.2f}")
        return True
    
    def get_balance(self) -> float:
        """
        Get the current account balance.
        
        Returns:
            float: Current balance
        """
        return self.balance
    
    def _add_transaction(self, transaction_type: str, amount: float):
        """
        Add a transaction to the history.
        
        Args:
            transaction_type (str): Type of transaction
            amount (float): Transaction amount
        """
        transaction = {
            'date': datetime.datetime.now(),
            'type': transaction_type,
            'amount': amount,
            'balance': self.balance
        }
        self.transaction_history.append(transaction)
    
    def display_details(self):
        """
        Display detailed account information.
        """
        print("\n" + "="*50)
        print(" ACCOUNT DETAILS")
        print("="*50)
        print(f"Account Number: {self.account_number}")
        print(f"Account Holder: {self.account_holder}")
        print(f"Current Balance: ${self.balance:.2f}")
        print(f"Account Created: {self.created_date.strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*50)
    
    def display_transaction_history(self, limit: int = 10):
        """
        Display recent transaction history.
        
        Args:
            limit (int): Maximum number of transactions to display
        """
        print("\n" + "="*60)
        print(" TRANSACTION HISTORY")
        print("="*60)
        
        if not self.transaction_history:
            print("No transactions found.")
            return
        
        # Show most recent transactions first
        recent_transactions = self.transaction_history[-limit:]
        recent_transactions.reverse()
        
        print(f"{'Date':<20} {'Type':<15} {'Amount':<12} {'Balance':<12}")
        print("-" * 60)
        
        for transaction in recent_transactions:
            date_str = transaction['date'].strftime('%Y-%m-%d %H:%M')
            amount_str = f"${abs(transaction['amount']):.2f}"
            balance_str = f"${transaction['balance']:.2f}"
            
            print(f"{date_str:<20} {transaction['type']:<15} {amount_str:<12} {balance_str:<12}")
        
        print("="*60)


class Bank:
    """Represents a bank that manages multiple accounts."""
    
    def __init__(self, bank_name: str = "Simple Bank"):
        """
        Initialize the bank.
        
        Args:
            bank_name (str): Name of the bank
        """
        self.bank_name = bank_name
        self.accounts: Dict[str, Account] = {}
        self.next_account_number = 1001
    
    def create_account(self, account_holder: str, initial_balance: float = 0.0) -> Optional[str]:
        """
        Create a new bank account.
        
        Args:
            account_holder (str): Name of the account holder
            initial_balance (float): Starting balance (default: 0.0)
            
        Returns:
            str: Account number of the created account
        """
        if not account_holder.strip():
            print(" Error: Account holder name cannot be empty!")
            return None
        
        if initial_balance < 0:
            print(" Error: Initial balance cannot be negative!")
            return None
        
        account_number = str(self.next_account_number)
        self.next_account_number += 1
        
        new_account = Account(account_number, account_holder.strip(), initial_balance)
        self.accounts[account_number] = new_account
        
        print(f"\n Account created successfully!")
        print(f" Account Number: {account_number}")
        print(f" Account Holder: {account_holder}")
        print(f" Initial Balance: ${initial_balance:.2f}")
        
        return account_number
    
    def get_account(self, account_number: str) -> Optional[Account]:
        """
        Retrieve an account by account number.
        
        Args:
            account_number (str): Account number to search for
            
        Returns:
            Account: Account object if found, None otherwise
        """
        return self.accounts.get(account_number)
    
    def transfer_money(self, from_account: str, to_account: str, amount: float) -> bool:
        """
        Transfer money between two accounts.
        
        Args:
            from_account (str): Source account number
            to_account (str): Destination account number
            amount (float): Amount to transfer
            
        Returns:
            bool: True if successful, False otherwise
        """
        if amount <= 0:
            print(" Error: Transfer amount must be positive!")
            return False
        
        # Get source account
        source = self.get_account(from_account)
        if not source:
            print(f" Error: Source account {from_account} not found!")
            return False
        
        # Get destination account
        destination = self.get_account(to_account)
        if not destination:
            print(f" Error: Destination account {to_account} not found!")
            return False
        
        # Check if source has sufficient balance
        if source.get_balance() < amount:
            print(f" Error: Insufficient funds in account {from_account}!")
            print(f"Available balance: ${source.get_balance():.2f}")
            return False
        
        # Perform the transfer
        source.balance -= amount
        destination.balance += amount
        
        # Record transactions
        source._add_transaction(f"Transfer to {to_account}", -amount)
        destination._add_transaction(f"Transfer from {from_account}", amount)
        
        print(f"\n Transfer successful!")
        print(f" Transferred ${amount:.2f} from {from_account} to {to_account}")
        print(f" Source balance: ${source.get_balance():.2f}")
        print(f" Destination balance: ${destination.get_balance():.2f}")
        
        return True
    
    def display_all_accounts(self):
        """
        Display summary of all accounts in the bank.
        """
        print("\n" + "="*70)
        print(f" {self.bank_name.upper()} - ALL ACCOUNTS")
        print("="*70)
        
        if not self.accounts:
            print("No accounts found.")
            return
        
        print(f"{'Account #':<12} {'Account Holder':<25} {'Balance':<15} {'Created':<15}")
        print("-" * 70)
        
        for account in self.accounts.values():
            created_date = account.created_date.strftime('%Y-%m-%d')
            print(f"{account.account_number:<12} {account.account_holder:<25} "
                  f"${account.balance:<14.2f} {created_date:<15}")
        
        print("="*70)
        print(f"Total Accounts: {len(self.accounts)}")
        total_balance = sum(account.balance for account in self.accounts.values())
        print(f"Total Bank Balance: ${total_balance:.2f}")
        print("="*70)


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*50)
    print(" SIMPLE BANKING SYSTEM")
    print("="*50)
    print("1.  Create New Account")
    print("2.  Deposit Money")
    print("3.  Withdraw Money")
    print("4.  Check Balance")
    print("5.  Transfer Money")
    print("6.  View Account Details")
    print("7.  View Transaction History")
    print("8.  View All Accounts")
    print("9.  Exit")
    print("="*50)


def get_float_input(prompt: str) -> float:
    """Get a valid float input from user."""
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print(" Please enter a valid number!")


def get_account_input(bank: Bank, prompt: str) -> Optional[Account]:
    """Get a valid account from user input."""
    account_number = input(prompt).strip()
    account = bank.get_account(account_number)
    
    if not account:
        print(f" Account {account_number} not found!")
        return None
    
    return account


def main():
    """Main function to run the banking system."""
    # Initialize the bank
    bank = Bank("Simple Community Bank")
    
    print("\n Welcome to the Simple Banking System!")
    print("This system allows you to manage bank accounts easily.")
    
    while True:
        display_menu()
        
        try:
            choice = input("\nEnter your choice (1-9): ").strip()
            
            if choice == "1":
                # Create new account
                print("\n CREATE NEW ACCOUNT")
                name = input("Enter account holder name: ").strip()
                initial_balance = get_float_input("Enter initial balance (0 or more): $")
                bank.create_account(name, initial_balance)
            
            elif choice == "2":
                # Deposit money
                print("\n💰 DEPOSIT MONEY")
                account = get_account_input(bank, "Enter account number: ")
                if account:
                    amount = get_float_input("Enter deposit amount: $")
                    account.deposit(amount)
            
            elif choice == "3":
                # Withdraw money
                print("\n WITHDRAW MONEY")
                account = get_account_input(bank, "Enter account number: ")
                if account:
                    amount = get_float_input("Enter withdrawal amount: $")
                    account.withdraw(amount)
            
            elif choice == "4":
                # Check balance
                print("\n CHECK BALANCE")
                account = get_account_input(bank, "Enter account number: ")
                if account:
                    print(f"\n Current Balance: ${account.get_balance():.2f}")
            
            elif choice == "5":
                # Transfer money
                print("\n TRANSFER MONEY")
                from_acc = input("Enter source account number: ").strip()
                to_acc = input("Enter destination account number: ").strip()
                amount = get_float_input("Enter transfer amount: $")
                bank.transfer_money(from_acc, to_acc, amount)
            
            elif choice == "6":
                # View account details
                print("\n ACCOUNT DETAILS")
                account = get_account_input(bank, "Enter account number: ")
                if account:
                    account.display_details()
            
            elif choice == "7":
                # View transaction history
                print("\n TRANSACTION HISTORY")
                account = get_account_input(bank, "Enter account number: ")
                if account:
                    limit = int(input("Enter number of transactions to show (default 10): ") or "10")
                    account.display_transaction_history(limit)
            
            elif choice == "8":
                # View all accounts
                bank.display_all_accounts()
            
            elif choice == "9":
                # Exit
                print("\n Thank you for using Simple Banking System!")
                print(" Have a great day!")
                break
            
            else:
                print(" Invalid choice! Please select 1-9.")
        
        except KeyboardInterrupt:
            print("\n\n Goodbye! Thanks for using Simple Banking System!")
            break
        except Exception as e:
            print(f" An error occurred: {e}")
            print("Please try again.")


if __name__ == "__main__":
    main()