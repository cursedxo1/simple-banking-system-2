# Simple Banking System 🏦

A user-friendly banking system implemented in Python that provides essential banking operations through an interactive menu interface.

## Features ✨

### Core Banking Operations
- **Create Account** - Open new bank accounts with initial balance
- **Deposit Money** - Add funds to existing accounts
- **Withdraw Money** - Remove funds with balance validation
- **Transfer Money** - Move funds between accounts
- **Check Balance** - View current account balance
- **Transaction History** - View detailed transaction records
- **Account Details** - Display comprehensive account information

### Additional Features
- **Error Handling** - Comprehensive validation and error messages
- **Transaction Tracking** - Complete history of all operations
- **Multiple Accounts** - Support for unlimited number of accounts
- **User-Friendly Interface** - Clean, emoji-enhanced menu system
- **Type Safety** - Full type hints for better code quality

## How to Use 🚀

### Running the Interactive System
```bash
python3 banking.py
```

### Running the Demo
```bash
python3 demo.py
```

## System Components 🏗️

### 1. Account Class
Represents individual bank accounts with:
- Account number (auto-generated)
- Account holder name
- Current balance
- Transaction history
- Creation timestamp

### 2. Bank Class
Manages multiple accounts with:
- Account creation and lookup
- Money transfers between accounts
- Account summary reports
- Comprehensive account management

### 3. Interactive Menu System
User-friendly interface with:
- Clear menu options
- Input validation
- Error handling
- Informative feedback

## Example Usage 📝

### Creating an Account
```
1. 🆕 Create New Account
Enter account holder name: John Doe
Enter initial balance (0 or more): $1000

🎉 Account created successfully!
📄 Account Number: 1001
👤 Account Holder: John Doe
💰 Initial Balance: $1000.00
```

### Making a Deposit
```
2. 💰 Deposit Money
Enter account number: 1001
Enter deposit amount: $500

✅ Successfully deposited $500.00
💰 New balance: $1500.00
```

### Transferring Money
```
5. 🔄 Transfer Money
Enter source account number: 1001
Enter destination account number: 1002
Enter transfer amount: $200

✅ Transfer successful!
💸 Transferred $200.00 from 1001 to 1002
💰 Source balance: $1300.00
💰 Destination balance: $700.00
```

## Code Structure 📋

### Files
- `banking.py` - Main banking system with interactive interface
- `demo.py` - Automated demonstration of all features
- `README.md` - This documentation file

### Key Classes and Methods

#### Account Class
- `__init__(account_number, account_holder, initial_balance)`
- `deposit(amount)` - Add money to account
- `withdraw(amount)` - Remove money from account
- `get_balance()` - Return current balance
- `display_details()` - Show account information
- `display_transaction_history(limit)` - Show recent transactions

#### Bank Class
- `__init__(bank_name)`
- `create_account(account_holder, initial_balance)` - Create new account
- `get_account(account_number)` - Retrieve account by number
- `transfer_money(from_account, to_account, amount)` - Transfer funds
- `display_all_accounts()` - Show all accounts summary

## Error Handling 🛡️

The system includes comprehensive error handling for:
- Invalid input amounts (negative or zero)
- Insufficient funds for withdrawals/transfers
- Non-existent account lookups
- Invalid account holder names
- Type conversion errors

## Security Features 🔒

- Input validation for all operations
- Balance verification before withdrawals
- Account existence verification for transfers
- Protection against negative balances
- Type safety with comprehensive type hints

## Requirements 📋

- Python 3.6 or higher
- No external dependencies required
- Works on Windows, macOS, and Linux

## Educational Purpose 🎓

This banking system is designed to be:
- **Easy to understand** - Clear, well-commented code
- **Educational** - Demonstrates OOP principles in Python
- **Practical** - Real-world banking operations
- **Extensible** - Easy to add new features

## Getting Started 🏁

1. Clone or download the files
2. Open terminal/command prompt
3. Navigate to the project directory
4. Run `python3 banking.py` to start the interactive system
5. Or run `python3 demo.py` to see an automated demonstration

## Example Menu Flow 🔄

```
🏦 SIMPLE BANKING SYSTEM
==================================================
1. 🆕 Create New Account
2. 💰 Deposit Money
3. 💸 Withdraw Money
4. 💳 Check Balance
5. 🔄 Transfer Money
6. 📋 View Account Details
7. 📊 View Transaction History
8. 📜 View All Accounts
9. ❌ Exit
==================================================
Enter your choice (1-9): 
```

Enjoy learning and using the Simple Banking System! 🎉