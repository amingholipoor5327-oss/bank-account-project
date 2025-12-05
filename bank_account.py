class BalanceException(Exception):
    """Exception raised for errors in the balance."""
    pass


class BankAccount:
    def init(self, account_name: str, initial_balance: float = 0.0):
        """
        Initialize a bank account.
        
        Args:
            account_name: Name of the account holder
            initial_balance: Initial balance (default: 0.0)
        """
        self.account_name = account_name
        self.balance = initial_balance
        print(f"\n🎉 Account created for {self.account_name}! Balance: ${self.balance:.2f}")
    
    def get_balance(self) -> float:
        """Return the current balance."""
        return self.balance
    
    def show_balance(self):
        """Display the current balance."""
        print(f"\n📊 Account: {self.account_name}")
        print(f"   Current Balance: ${self.balance:.2f}")
    
    def deposit(self, amount: float) -> float:
        """
        Deposit money into the account.
        
        Args:
            amount: Amount to deposit (must be positive)
        
        Returns:
            New balance after deposit
        """
        if amount <= 0:
            raise ValueError("Deposit amount must be positive!")
        
        print(f"\n➕ Depositing ${amount:.2f}...")
        self.balance += amount
        self.show_balance()
        return self.balance
    
    def _check_balance(self, amount: float):
        """Internal method to check if balance is sufficient."""
        if self.balance < amount:
            raise BalanceException(
                f"Insufficient balance! Available: ${self.balance:.2f}, Required: ${amount:.2f}"
            )
    
    def withdraw(self, amount: float) -> float:
        """
        Withdraw money from the account.
        
        Args:
            amount: Amount to withdraw
        
        Returns:
            New balance after withdrawal
        
        Raises:
            BalanceException: If insufficient funds
        """
        print(f"\n➖ Attempting to withdraw ${amount:.2f}...")
        
        try:
            self._check_balance(amount)
            self.balance -= amount
            print("✅ Withdrawal successful!")
            self.show_balance()
            return self.balance
            
        except BalanceException as e:
            print(f"❌ Withdrawal failed: {e}")
            raise
    
    def transfer(self, amount: float, target_account: 'BankAccount') -> tuple:
        """
        Transfer money to another account.
        
        Args:
            amount: Amount to transfer
            target_account: Target BankAccount object
        
        Returns:
            Tuple of (source_new_balance, target_new_balance)
        """
        print(f"\n🔄 Transferring ${amount:.2f} to {target_account.account_name}...")
        
        try:
            # Withdraw from this account
            self.withdraw(amount)
            
            # Deposit to target account
            target_account.deposit(amount)
            
            print(f"✅ Transfer completed successfully!")
            return self.balance, target_account.balance
            
        except BalanceException:
            print("❌ Transfer cancelled due to insufficient funds.")
            raise
    
    def apply_interest(self, rate: float = 0.05):
        """
        Apply interest to the account.
        
        Args:
            rate: Interest rate (default: 5% = 0.05)
        """
        print(f"\n💰 Applying {rate*100:.1f}% interest...")
        interest = self.balance * rate
        self.balance += interest
        print(f"   Interest earned: ${interest:.2f}")
        self.show_balance()


class SavingsAccount(BankAccount):
    """A savings account with interest rate."""
    
    def init(self, account_name: str, initial_balance: float = 0.0, interest_rate: float = 0.03):
        """
        Initialize a savings account.
        
        Args:
            account_name: Name of account holder
            initial_balance: Initial balance
            interest_rate: Annual interest rate (default: 3% = 0.03)
        """
        """
        Initialize a savings account.
        
        Args:
            account_name: Name of account holder
            initial_balance: Initial balance
            interest_rate: Annual interest rate (default: 3% = 0.03)
        """
        super().__init__(account_name, initial_balance)
        self.interest_rate = interest_rate
        print(f"   This is a Savings Account with {self.interest_rate*100:.1f}% interest rate")
    
    def apply_monthly_interest(self):
        """Apply monthly interest (1/12 of annual rate)."""
        monthly_rate = self.interest_rate / 12
        self.apply_interest(monthly_rate)


class PremiumAccount(BankAccount):
    """A premium account with transfer fee."""
    
    def init(self, account_name: str, initial_balance: float = 0.0, transfer_fee: float = 5.0):
        """
        Initialize a premium account.
        
        Args:
            account_name: Name of account holder
            initial_balance: Initial balance
            transfer_fee: Fee for each transfer (default: $5.0)
        """
        super().__init__(account_name, initial_balance)
        self.transfer_fee = transfer_fee
        print(f"   This is a Premium Account with ${self.transfer_fee:.2f} transfer fee")
    
    def transfer(self, amount: float, target_account: 'BankAccount') -> tuple:
        """
        Transfer with fee.
        
        Args:
            amount: Amount to transfer
            target_account: Target account
        
        Returns:
            Tuple of (source_new_balance, target_new_balance)
        """
        total_amount = amount + self.transfer_fee
        
        print(f"\n🏦 Premium Account Transfer (Fee: ${self.transfer_fee:.2f})")
        print(f"   Total debit: ${total_amount:.2f} (${amount:.2f} + ${self.transfer_fee:.2f} fee)")
        
        # Use parent's transfer method with total amount
        return super().transfer(total_amount, target_account)


# مثال استفاده از کلاس‌ها
def main():
    """Example usage of the banking system."""
    
    print("=" * 50)
    print("BANKING SYSTEM DEMO")
    print("=" * 50)
    
    # Create accounts
    john = BankAccount("John Doe", 1000)
    jane = SavingsAccount("Jane Smith", 2000, 0.04)
    bob = PremiumAccount("Bob Johnson", 3000, 7.5)
    
    print("\n" + "=" * 50)
    print("TRANSACTION EXAMPLES")
    print("=" * 50)
    
    # Deposit example
    john.deposit(500)
    
    # Withdraw example
    try:
        john.withdraw(200)
    except BalanceException:
        pass
    
    # Transfer example
    try:
        bob.transfer(1000, john)
    except BalanceException:
        pass
    
    # Apply interest
    jane.apply_monthly_interest()
    
    print("\n" + "=" * 50)
    print("FINAL BALANCES")
    print("=" * 50)
    john.show_balance()
    jane.show_balance()
    bob.show_balance()


 