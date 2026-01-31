class CreditCardPayment:
    def __init__(self, card_number, cvv):
        self.card_number = card_number
        self.cvv = cvv

    def pay(self, amount):
        print(
            f"Charging {amount} to Credit Card ending in {self.card_number[-4:]}")


class PayPalPayment:
    def __init__(self, email):
        self.email = email

    def pay(self, amount):
        print(f"Processing PayPal request for {self.email}: Amount {amount}.")


class BitcoinPayment:
    def __init__(self, wallet_address):
        self.wallet_address = wallet_address

    def pay(self, amount):
        print(
            f"Verifying Blockchain transaction of {amount} for {self.wallet_address}.")


def process_transaction(payment_obj, amount):
    payment_obj.pay(amount)


# --- TEST CASES ---

# 1. Setup the different payment objects
# Notice: We are treating them all as just "payment methods"
my_card = CreditCardPayment("1234567890123456", "123")
my_paypal = PayPalPayment("johndoe@example.com")
my_bitcoin = BitcoinPayment("1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa")

print("--- Test 1: Credit Card Transaction ---")
# The function works with a Card object
process_transaction(my_card, 100)

print("\n--- Test 2: PayPal Transaction ---")
# The SAME function works with a PayPal object
process_transaction(my_paypal, 50)

print("\n--- Test 3: Bitcoin Transaction ---")
# The SAME function works with a Bitcoin object
process_transaction(my_bitcoin, 0.004)

print("\n--- Test 4: List Iteration (Real Power of Polymorphism) ---")
# Imagine a shopping cart with mixed payment methods saved
saved_methods = [my_card, my_paypal, my_bitcoin]

for method in saved_methods:
    # We don't need to check "if type is card" or "if type is paypal"
    # We just say "pay()", and it works.
    process_transaction(method, 10)
