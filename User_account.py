from bank_account import BankAccount, SavingsAccount, PremiumAccount, BalanceException

def main():
    """Demo of banking system with proper usage"""
    
    print("=" * 60)
    print("🏦 BANKING SYSTEM - USER ACCOUNTS DEMO")
    print("=" * 60)
    
    # ایجاد حساب‌های مختلف
    amin = BankAccount("Amin", 1200.0)
    sara = BankAccount("Sara", 1000.0)
    
    print("\n" + "-" * 40)
    print("📋 ACCOUNT CREATION")
    print("-" * 40)
    print(f"✅ Created account for {amin.account_name} with ${amin.get_balance():.2f}")
    print(f"✅ Created account for {sara.account_name} with ${sara.get_balance():.2f}")
    
    # نمایش موجودی
    print("\n" + "-" * 40)
    print("💰 INITIAL BALANCES")
    print("-" * 40)
    amin.show_balance()
    sara.show_balance()
    
    # واریز
    print("\n" + "-" * 40)
    print("➕ DEPOSIT OPERATIONS")
    print("-" * 40)
    try:
        amin.deposit(500.0)
        sara.deposit(200.0)
    except ValueError as e:
        print(f"❌ Deposit error: {e}")
    
    # برداشت
    print("\n" + "-" * 40)
    print("➖ WITHDRAWAL OPERATIONS")
    print("-" * 40)
    try:
        amin.withdraw(100.0)
        sara.withdraw(200.0)
    except BalanceException as e:
        print(f"⚠️  Withdrawal warning: {e}")
    
    # انتقال (نسخه اصلی)
    print("\n" + "-" * 40)
    print("🔄 TRANSFER OPERATION - Sara to Amin")
    print("-" * 40)
    try:
        # این انتقال باید موفق باشد
        sara.transfer(300.0, amin)
    except BalanceException as e:
        print(f"❌ Transfer failed: {e}")
    
    # ایجاد حساب پس‌انداز برای نمایش قابلیت‌های بیشتر
    print("\n" + "-" * 40)
    print("💎 CREATING SAVINGS ACCOUNT")
    print("-" * 40)
    mahsa = SavingsAccount("Mahsa", 5000.0, 0.04)  # حساب پس‌انداز با 4% سود
    
    # انتقال از حساب عادی به حساب پس‌انداز
    print("\n" + "-" * 40)
    print("🔄 TRANSFER TO SAVINGS ACCOUNT")
    print("-" * 40)
    try:
        amin.transfer(400.0, mahsa)
    except BalanceException as e:
        print(f"❌ Transfer to savings failed: {e}")
    
    # اعمال سود ماهانه
    print("\n" + "-" * 40)
    print("📈 APPLYING MONTHLY INTEREST")
    print("-" * 40)
    mahsa.apply_monthly_interest()
    
    # ایجاد حساب پریمیوم
    print("\n" + "-" * 40)
    print("👑 CREATING PREMIUM ACCOUNT")
    print("-" * 40)
    reza = PremiumAccount("Reza", 8000.0, 10.0)  # حساب پریمیوم با کارمزد 10 دلار
    
    # انتقال از حساب پریمیوم
    print("\n" + "-" * 40)
    print("🏦 PREMIUM ACCOUNT TRANSFER")
    print("-" * 40)
    try:
        reza.transfer(1000.0, sara)  # شامل 10 دلار کارمزد می‌شود
    except BalanceException as e:
        print(f"❌ Premium transfer failed: {e}")
    
    # نمایش موجودی نهایی
    print("\n" + "=" * 60)
    print("📊 FINAL ACCOUNT BALANCES")
    print("=" * 60)
    
    accounts = [amin, sara, mahsa, reza]
    
    for account in accounts:
        account.show_balance()
    
    # جمع کل موجودی‌ها
    total_balance = sum(acc.get_balance() for acc in accounts)
    print(f"\n💰 TOTAL BANK BALANCE: ${total_balance:.2f}")
    
    print("\n" + "=" * 60)
    print("🎉 DEMO COMPLETED SUCCESSFULLY!")
    print("=" * 60)

def test_edge_cases():
    """Test edge cases and error handling"""
    print("\n\n" + "=" * 60)
    print("🧪 TESTING EDGE CASES")
    print("=" * 60)
    
    # تست حساب با موجودی صفر
    empty_account = BankAccount("Empty Account", 0.0)
    
    # تست برداشت بیشتر از موجودی
    print("\n❌ Testing withdrawal with insufficient funds:")
    try:
        empty_account.withdraw(100.0)
    except BalanceException as e:
        print(f"   Expected error: {e}")
    
    # تست واریز منفی
    print("\n❌ Testing negative deposit:")
    try:
        empty_account.deposit(-50.0)
    except ValueError as e:
        print(f"   Expected error: {e}")
    
    # تست انتقال بدون موجودی کافی
    print("\n❌ Testing transfer without funds:")
    test1 = BankAccount("Test1", 50.0)
    test2 = BankAccount("Test2", 0.0)
    
    try:
        test1.transfer(100.0, test2)
    except BalanceException as e:
        print(f"   Expected error: {e}")