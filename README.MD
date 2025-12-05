# 🏦 Python Banking System

یک سیستم بانکداری شیءگرا (OOP) در پایتون که مدیریت حساب‌های بانکی، تراکنش‌ها و انواع مختلف حساب‌ها را شبیه‌سازی می‌کند.

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active-success)

## ✨ ویژگی‌های کلیدی

- ✅ سیستم حساب بانکی کامل (ایجاد، واریز، برداشت، انتقال)
- ✅ سه نوع حساب مختلف:
  - حساب عادی (BankAccount)
  - حساب پس‌انداز با سود (SavingsAccount)
  - حساب ویژه با کارمزد (PremiumAccount)
- ✅ مدیریت خطای پیشرفته با Exceptionهای سفارشی
- ✅ اصول SOLID و شیءگرایی به صورت صحیح پیاده‌سازی شده
- ✅ مستندسازی کامل با docstring و type hints
- ✅ تست سناریوهای واقعی بانکی

## 📸 پیش‌نمایش

`python
# ایجاد حساب‌های مختلف
amin = BankAccount("Amin", 1200)
sara = SavingsAccount("Sara", 2000, 0.04)
reza = PremiumAccount("Reza", 3000, 5.0)

# انجام تراکنش‌ها
amin.deposit(500)                    # واریز
sara.withdraw(200)                   # برداشت
amin.transfer(300, sara)             # انتقال
sara.apply_monthly_interest()        # سود ماهانه
