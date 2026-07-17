# ============================================
#        CURRENCY CONVERTER
#        Created by Fahim Aziz Laskar
# ============================================

print("=" * 50)
print("      WELCOME TO CURRENCY CONVERTER")
print("=" * 50)

print("\nAvailable Currencies")
print("1. INR (Indian Rupee)")
print("2. USD (US Dollar)")
print("3. EUR (Euro)")
print("4. GBP (British Pound)")

print("\nNote: Exchange rates are fixed for practice.")

# Fixed Exchange Rates
usd_to_inr = 86
eur_to_inr = 100
gbp_to_inr = 116

choice = input("\nConvert FROM (USD / EUR / GBP): ").upper()

amount = float(input("Enter Amount: "))

if choice == "USD":
    result = amount * usd_to_inr
    print(f"\n{amount} USD = ₹{result:.2f} INR")

elif choice == "EUR":
    result = amount * eur_to_inr
    print(f"\n{amount} EUR = ₹{result:.2f} INR")

elif choice == "GBP":
    result = amount * gbp_to_inr
    print(f"\n{amount} GBP = ₹{result:.2f} INR")

else:
    print("\nInvalid Currency!")

print("\nThank you for using Currency Converter!")
