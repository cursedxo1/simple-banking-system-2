#!/usr/bin/env python3
"""
Demo script for the Simple Banking System
This script demonstrates all the features of the banking system programmatically.
"""

from banking import Bank, Account

def run_demo():
    """Run a comprehensive demo of the banking system."""
    print(" SIMPLE BANKING SYSTEM DEMO")
    print("=" * 50)
    
    # Initialize the bank
    bank = Bank("Demo Community Bank")
    
    # Demo 1: Create accounts
    print("\n1️ Creating bank accounts...")
    acc1 = bank.create_account("Alice Johnson", 1000.0)
    acc2 = bank.create_account("Bob Smith", 500.0)
    acc3 = bank.create_account("Charlie Brown", 0.0)
    
    # Demo 2: Deposit money
    print("\n2️ Making deposits...")
    alice_account = bank.get_account(acc1)
    charlie_account = bank.get_account(acc3)
    
    if alice_account:
        alice_account.deposit(250.0)
    if charlie_account:
        charlie_account.deposit(100.0)
    
    # Demo 3: Withdraw money
    print("\n3️ Making withdrawals...")
    bob_account = bank.get_account(acc2)
    if bob_account:
        bob_account.withdraw(150.0)
    
    # Demo 4: Check balances
    print("\n4️ Checking balances...")
    if alice_account:
        print(f"Alice's balance: ${alice_account.get_balance():.2f}")
    if bob_account:
        print(f"Bob's balance: ${bob_account.get_balance():.2f}")
    if charlie_account:
        print(f"Charlie's balance: ${charlie_account.get_balance():.2f}")
    
    # Demo 5: Transfer money
    print("\n5️ Transferring money...")
    bank.transfer_money(acc1, acc3, 200.0)  # Alice to Charlie
    
    # Demo 6: Show account details
    print("\n6️ Account details...")
    if alice_account:
        alice_account.display_details()
    
    # Demo 7: Show transaction history
    print("\n7️ Transaction history...")
    if alice_account:
        alice_account.display_transaction_history()
    
    # Demo 8: Show all accounts
    print("\n8️ All accounts summary...")
    bank.display_all_accounts()
    
    # Demo 9: Error handling
    print("\n9️ Error handling examples...")
    print("Trying to withdraw more than available balance:")
    if charlie_account:
        charlie_account.withdraw(1000.0)  # Should fail
    
    print("\nTrying to transfer to non-existent account:")
    bank.transfer_money(acc1, "9999", 50.0)  # Should fail
    
    print("\n Demo completed! All features working correctly.")

if __name__ == "__main__":
    run_demo()